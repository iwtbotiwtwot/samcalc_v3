
### The exact cost of adaptivity on larger rings

For **every odd prime p and e≥1** let m=p^e. On the full family of binary antipodal layouts on 2m slots, the minimum worst-case number of observations for reconstruction up to translation is

|Protocol|Real readings|
|---|---:|
|Adaptive|e|
|Fixed list|e + (e−1)(e−2)/2|

A query is a single translation-invariant Fourier monomial, read through a fixed real projection. It may use conjugates. The constructions use four factors each. The lower bounds allow the full complex response and arbitrary degrees, keeping the restriction to one monomial per query. Products that are sums of distinct monomials are outside this cost model. The theorem concerns full layout recovery, which suffices to predict transport for any chosen spacing. The number needed solely to predict winding can be smaller.

**Notation.** F uses length 2m. Label odd frequencies by their residue in Z/m, always taking the unique odd lift. Call the order-p^j residues shell j. Shell 0 consists of physical frequency m. Its Fourier value is odd, made positive by a one-site shift. Shell j>0 is either entirely present or entirely absent by cyclotomic conjugacy. The other nonconstant even modes vanish. As before a real-plus-imaginary projection retains the full exact complex response because i is outside the odd cyclotomic field.

For x=p^(e−j), use the query

    Q_j = F(x)² conjugate(F(2x−m) F(m)).

For k>l≥1, x=p^(e−k), z=p^(e−l), also define

    L_kl = F(x) F(z−x+m) conjugate(F(z) F(m)).

Here the displayed arguments are actual odd frequencies modulo 2m. The first two arguments in L are both on shell k. Thus, if k is present, the link detects shell l's presence as well as relating its phases.

**Adaptive construction.** Ask Q_j in descending order until the first nonzero shell k. Then ask L_kl for every l<k down to 1. With no nonzero shell the layout is alternating. Otherwise compare two layouts yielding identical observations. Let a,b be their positive shell-0 values. On shell k the doubling argument above gives a common modulus ratio r=(a/b)^(1/3). On each present lower shell the link forces the same ratio because r² r_l b/a=1, using all Galois conjugates. Parseval gives the previous identity with m replacing p. In the putative case a<b, the reduced ratio b/a=r₀³/s₀³ has **both r₀ and s₀ odd**. Thus m²=d²(r₀²+s₀²)(r₀⁴+s₀⁴) is impossible by parity. No primality of m is needed at this step.

On shell k, z(2x)=z(x)² in residue notation for the phase ratio. Iteration makes z(x) an odd-order root of unity in the p^k-th cyclotomic field, hence a p^k-th root. Its conjugates are therefore a translation on that shell. Align by an even shift. Every link now gives equality on its lower shell, completing the adaptive upper bound.

**Why exactly e queries are necessary even adaptively.** In CRT coordinates (parity, residue modulo m), a layout selects one parity for each residue. Let S be the residues selecting even. Its signed indicator 2·1_S−1 has transform on Z/m equal to the physical odd spectrum under a fixed relabeling (the character on the odd factor uses frequency divided by 2 modulo m). Translations act by cyclic shift and possible complementation.

For each k≥2 put n=p^k, b=n/p. Periodically repeat either set

    {0,…,b−1}   or   ({0,…,b−1} minus {1}) union {1+b}

from Z/n to Z/m. They have one point per column modulo b. Thus all nonconstant Fourier support lies on shell k. They are inequivalent since only the first is a cyclic interval on Z/n and complementation changes size. The common absolute F(m) is m(1−2/p). For shell 1 when p≥5 use {0,1} and {0,2} on Z/p. These have a different shell-0 magnitude, so the following detail matters.

Follow a transcript returning zero on every query involving a positive shell and the value for magnitude m(1−2/p) on queries involving none. Translation invariance makes the sign of F(m) immaterial on the latter. If fewer than e queries are asked and at least one is shell-free, some shell k≥2 has not been queried in isolation. Both of its witnesses fit that transcript. If there is no shell-free query, some positive shell is missed in isolation. The same argument works there, including shell 1 with the two-element examples for p≥5. For p=3 and a missed shell 1 use the alternating layout and a single selected residue modulo 3. This also handles e=1 with no readings. All mixed-shell queries vanish on these tests. A query with a nonconstant even factor vanishes identically.

**Fixed construction.** Ask all e queries Q_j and all links L_kl with k>l≥2. The individual queries give common modulus ratios as above. Use the highest present shell to align everything down through shell 2. If shell 1 alone is present, align it directly. Otherwise only shell 1 remains. Its phase ratio taken separately is a translation. In parity coordinates this means the p column means of 1_S modulo p are shifted cyclically. But the difference of the two indicators is constant on each column since it has only order-p frequencies. Each mixed column must have zero difference because its entries already include both 0 and 1. At least one mixed column exists when any higher shell is present. If the cyclic shift of the means were nonzero, this one mixed mean would propagate unchanged around all p columns, so the two mean arrays would be identical anyway. Hence no link to shell 1 is needed.

**Every other link is necessary in a fixed protocol.** For each k>l≥2 work first modulo n=p^k and repeat to m. In residue class 0 modulo p take the multiples of p from 0 up to but excluding p^(k−1). In residue class 1 take all points equal to 1 modulo p^l in the first layout, and all equal to 1+p^(l−1) modulo p^l in the second. No other points belong to S.

The first part has one selected point in each column modulo p^(k−1) within residue 0 modulo p. Its Fourier support is confined to shells 0,1,k. The second part has support through l and changes only on shell l. These layouts cannot be translates. The two occupied residue classes force shift zero modulo p, and the first part is a proper interval on the multiples of p, forcing shift zero modulo n. Complementation is excluded by size. On shells through l the second layout is a translate of the first because the first part's low modes are unchanged by the shift p^(l−1). Thus a distinguishing invariant monomial must involve both k and l. Any factor above k or strictly between k and l makes it vanish. Its two highest distinct positive shell orders must therefore be exactly k,l. Each such pair requires its own query, in addition to the e readings forced on the single-shell examples. This matches the construction.

**Checks.** `python3 powershell.py` uses exact integral polynomial reduction modulo Φ_(2p^e). It recovers all 30 length-18 antipodal necklaces with the two adaptive readings, including 28 with top shell present. powershell.txt also records full smaller prime checks and single-shell and missing-link witnesses up to length 250. The argument for all lengths is algebraic. How the attainable noise margin scales when each product is a measured amplitude is a separate question.
