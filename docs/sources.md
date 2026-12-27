# Source and release notes

[Home](../README.md) · [Introduction](README.md)

## Duck 0.3.0

All three editions include the [Duck Research Exchange](../research/README.md) client. Research and Native now write a study summary beside the results index. The GEN7 runner and SAMcalc arithmetic are unchanged.

## Research and Native 0.2.0

The two editions use a shared runner and study format. Local checks covered scripted peers, evidence links, log replay, detection of changed files and read-only engine discovery against IRONCLAD-R32 (Duck 2.3.5, core 0.11.3, 254 operations). Live model sessions, multi-machine execution and SLC job execution were not tested in this release environment. The systemd user bus was inaccessible. Engine software and workstation data are excluded from distribution.

## Duck Essential 0.2.0

The public command line wraps the GEN7 runner. The Essential option supplies a local SAMcalc engine file to each peer and shares named readings literally. Its demo uses two scripts in place of live Codex sessions. The numerical engine is the same in both distributions. See [build instructions](../CONTRIBUTING.md).

## Duck 7.5.3

The runner comes from GEN7, with its source identity recorded in Run 108, session `20261226T080141Z`. The original runner SHA-256 is `08c6dec692d610403e43f8b90a5a04edae3258b5c5d6ed841032eceb7981865f`.

This distribution copy removes the workstation's default engine location, checks for an explicit engine location when the menu is enabled and uses example hostnames in the help. The local demo selects the engine-free mode. The research session files, external engine and model services are separate.

## SAMcalc 3.0.0

The calculator, Gaussian kernel, Python entry points and tests come from the standalone 3.0.0 distribution. The engine retains the lowercase Python module name `samcalc_v3_0`. The short launch command is `python3 SAMcalc/samcalc.py`.

## Reading

Sean Brady, *Foundations of SAM-Native Arithmetic*, Revision 5, December 26, 2026. [PDF](SAM_Native_Arithmetic_Foundations_20261226_rev5.pdf) · [LaTeX source](SAM_Native_Arithmetic_Foundations_20261226_rev5.tex). The first investigation uses the signed work and recovery example on pages 2–4.

## Publication status

This is a pre-release. The software uses Apache 2.0 and the manuscript uses CC BY 4.0. See the [reuse guide](../LICENSING.md).
