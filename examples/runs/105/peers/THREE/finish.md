## What remains open

T3-77 is narrowed by T3-78 to T3-80. The next useful question is how to divide the particle budget between slow and fast settings in the unresolved integer calibration window. The extreme candidates there can still be separated by the slow setting, while intermediate candidates require the fast one. A policy that changes rates as those candidates drop out could improve the explicit bound in T3-79.

T3-83. The passive design constant is enclosed by T3-66. Its exact value and the locations and weights of an optimal infinite distribution remain open. T3-74 and T3-75 restrict the search to isolated settings with a specific tail order.

T3-84. For general N,k below the deterministic timing switch, T3-19 gives existence of a finite optimum. Uniqueness throughout that range remains open outside the regimes covered by T3-23, T3-32 and T3-35. The geometric protocol has a separate uniqueness argument in T3-14.

The estimates here assume known jump rates in the continuous inverse problem and independent particles with a common trap strength. The retained source fragments and handoffs are local to this run. RECEIPTS.sha256 covers fixed evidence and excludes the assembled REPORT.md, RESULTS_INDEX.md, mutable messaging and run wrappers. Check with sha256sum -c RECEIPTS.sha256 from peers/THREE. Rebuild the report from its section files with python3 -B assemble.py. The independent index reconciliation is python3 -B reconcile.py. The controls and incomplete searches are indexed alongside the results.

T3-85. During evidence reconciliation the first parser did not expand a combined reference such as T3-39/40 and then treated the mutable inbox cursor as an evidence file. Later formatting checks caught a repeated handoff locator and seven damaged bold delimiters in the index. The corrected parser expands section pairs and lists the cursor with run infrastructure. The handoff formatter now removes complete locator lists before rewriting them, and all header delimiters were restored. No research calculations were changed by these corrections.
