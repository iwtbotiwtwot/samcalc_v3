# SAMcalc 4.1 · Observation and reconstruction

Run ./duck4 --private --no-ai from this directory. The 103 lab examples include all previous entries. Use guide lab for literal syntax. Optional GMP operations require their backend. The gln command requires the local index. The mathematical operations work independently of both.

    faces +--+ +---
    unfaces 0 0 0 0 0 +-??????
    orbitread 1 2 ; 0 1 | 0 1 | 0 1
    probes 1 2 0 ; 0 1 3 ; 0 0 1
    margin 6 4 1 0 3
    pairprofile 4 0 0 - 0
    pilot 10110010
    unpilot 2 16/121
    gln pow_mem_sols
    gln @103965:61

Import samcalc_v4_1 from SAMcalc. Use experiment_receipt(command) and replay_experiment(receipt). Fractions appear as strings in JSON. Matrix rows use rational arithmetic. observe(A,x,u) measures s(k)=u A^k x. It returns operator, vector and scalar orders, oldest-first weights, samples, Hankel rank and order drops. Order zero denotes the zero sequence. The Python function observe is distinct from the preexisting discrete observe desk command. operator_order(A) uses flattened powers. family_observations(form,assignments,start,readout) streams literal matrix templates with signed parameter names and rational substitutions.

probe_design(n) yields the LM-X01-D/F fixed optimal pairs through dimension three and the larger E grid thereafter. probe_matrix(A,all_pairs=True) uses one-based hits. The default stops at the first maximum using the known matrix. hidden_modes(n,pairs) constructs a full-order counterexample for up to n(n−1) fixed pairs, with zero-based missing eigendirections. The E/F proof reports distinguish exact certificates from Lean coverage. See ../LeanMachine/GLnDesk/{D,E,F}/REPORT.md.

Run 122 sources are under ../GEN7/Run_122/duck_run_20261231T040120Z/peers. recovery_margin follows FOUR-002 for the installed layout and worst-case integer budgets. pair_profile adapts THREE/blocks.py and counts distinct ordered pairs. Use 2T for pair limits corresponding to tolerance T. None masks an existing slot. binary_jumps(q,mse,weight,error) follows TWO-003 for known binary weight, exact uniform phases and absolute errors below 1/q. pilot_measure and pilot_decode adapt ONE/demo.py for the noiseless fractional (1,−2)/11 pilot. Constants cannot be distinguished. Do not mix those two measurement models.

gln_lookup(query,limit=8,root=None) searches names, paths and indexed source heads. Pass @module:line to load an excerpt after hash verification. DUCK_GLN selects a GLnDesk directory. The archive remains outside the package. Text from the index is for inspection only.

Rebuild from the retained 4.0 engine and tools/extensions.txt using bash tools/rebuild.sh. Run bash checks/run.sh on this host. The original 4.0 tree stays unchanged. Initial test logs preserve a sign error in the test inverse and the command collision resolved with orbitread.
