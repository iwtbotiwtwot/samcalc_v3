# Duck Essentials 1.3.0 · SAMcalc 4.3.0 release

Run bash tools/rebuild.sh and bash tools/vector43.sh. Launch with SAM_VECTOR43="$PWD/dist/vector43.so" ./duck4 --private --no-ai. Only select your own trusted local library. The wheel and portable apps use Python if no library is selected. Compile separately on each target CPU.

The lab has 141 commands. See [4.2](UPGRADE42.md) for earlier features. The catalog contains 766 Lean declarations. See Duck/ui/guides/Lab.md for the current inputs.

Run ./duck4 disk-mul left.txt right.txt fresh-directory --width 1024 to multiply unsigned decimal files containing only digits, without a trailing newline. Use --stop 5 for an intentional stop after five new diagonals. Repeat without --stop to resume. The directory holds input identity, hashed carry blocks and product.txt. Keep inputs unchanged and use trusted private storage. Corruption checks protect against accidental changes. This scalar block algorithm uses quadratic block-pair work and bounded operand buffers. It does not implement disk-backed FFT or out-of-core pi.

Run SAM_VECTOR43="$PWD/dist/vector43.so" python3 -B checks/test43.py on the research host with the existing independent GMP comparison installation. Run bash checks/run.sh for baseline regression tests.


## Performance checks

Run these commands in the build directory. The GMP option uses the existing local installation. Both backends use exact integer Chudnovsky sums and interval checks on the final rounding. MPFR supplies the independent reference in tests.

```sh
export SAM_VECTOR43="$PWD/dist/vector43.so"
export DUCK_GMP="/absolute/path/to/your/gmpy2-package-parent"
./duck4 pi-job 100000 --workers 2 --cache-merges --dir ./native-work
./duck4 pi-job 10000000 --workers 2 --backend gmp --dir ./gmp-work
```

The native limit is one million decimal places. Optional GMP extends this to ten million. Use --cache-merges to retain internal nodes of the binary splitting tree. This trades disk space and extra writes for restart speed. The existing block hashes identify a reusable subtree. Final arithmetic still requires memory. Reusing checkpoints between backends is supported. Always use fresh directories for independent benchmarks.

The new exact convolution path uses two modular transforms and centered reconstruction when the coefficient bound permits it. It falls back to packed arithmetic outside its limits. Large balanced integer multiplication uses base 65536 and compiled carries. Automatic dispatch uses the transform when both operands are at least 131072 bytes, the larger is at most twice the smaller, and their combined length minus one is at most 2097152 bytes. Use large_product(a,b) from samcalc_v4_3 in Python. The transform also accelerates eligible products in the native pi merge and final rounding stages.

- checks/products43.py compares signed convolution with the existing direct or packed method and integer products with Python and GMP. The latter uses three rotated timings with preconstructed operands. The two polynomial timings are single observations.
- checks/pi43.py uses fresh working directories and times processes through completion including startup and file output. y-cruncher uses Chudnovsky, 20 extra digits, verification on, RAM mode and -TD:2. Duck uses two leaf workers followed by a serial merge. Only the 100000-place cases enable merge caching. Checkpoint damage tests and MPFR checks are outside timing. Timings are single local observations.
- checks/native43.py compares the native million-place result with the retained digest from the independent comparison.
