
### How to read the arithmetic papers together

The same letters recur in different experiments. In F1–F5, Θ is the supremum of the real parts of the nontrivial zeros of ζ. The edge Θ=1/2 is the ordinary RH case. The independent estimate in M4.3 remains open. F6 treats a finite census. Throughout this guide log denotes the natural logarithm unless the base is shown.

**Which history?** The ordinary coefficients are μ(n). In a paired history a matching P partitions the primes ≥5 into pairs. Its coefficients f_P(n) are those of ∏_{(p,q)∈P}(1−p^(−s)−q^(−s)). Thus at most one arm of each pair can occur in a term. Both choices use the weight t^ω(n), with ω counting distinct prime divisors. Use V_t(x) for the prefix sum through x. In F2 the pairing is fixed along the path. F3 distinguishes one permanent matching from optimization separately at each size. F1 and F4 specify the uniformity of each test separately. See D/REPORT.md F50, F69, F73–78 and F93.

**Which energy?** F2 uses P_X(t)=1+∫₁^X V_t(v)² dv/v² for real t, extended to a polynomial by the same square. Here the upper integral limit is the cutoff X. The interior readings of M4.52–53 use E(u)=P_X(1−u), so the endpoint is u=0. In F1, M4.34 uses a power of the distance to the cutoff inside a signed sum. In F4 the raw prefix S_m(j)=V_m(j) is taken before separating the signs. For M4.97–104 set n=ceil(m^(1/a)), X=2^n, B=bitlength(n). For each sign the explicit D (166.1) comparison is

    1 + Σ_{j=1}^X [±S_m(j)]₊² / (j(j+1) 2^floor((2b−1)floor(log₂ j))) ≤ 2^ceil(n/B²).

Here [v]₊=max(0,v). The exponent b is the tested line, B(a) is the frontier and B without an argument is a bit count. The original comparison in M4.63 uses another cutoff and weight.

**Which signs?** F5 compares two different observations. For D F172 take X=2^N, N/2<j<N, H=1 and U=0. At each r from 1 through X first replace H by (Nr−j)H and then replace U by NrU+a_r H with a_r either the Möbius or the Liouville sequence. The resulting U_j enters M4.1. In E T83 instead take b₅₄(n)=floor(log₅₄ lcm(1,…,n)), t_i=floor(1/2+(b₅₄(8i²)−2b₅₄(4i²))/(128i)), and read whether ε t_i≥2^v₂(i) with one fixed ε=±1. The run lengths in M4.13 refer to that binary word. In THREE C2 the rotating signs are a third record, from D F132. Its distance from compatible words and the number of minimizers are distinct questions. See ../THREE/REPORT.md C2 and M4.65–68,74.

### Measurement models in F7–F10

**F7 and F8** — For the chain with mass matrix M and stiffness matrix K, positive Laplace probes use the pencil K+tM at t=s²>0. The scalar at one end is a diagonal resolvent entry. In the unit undamped quadrature experiment of B F105-45, θ_l=(2l−1)π/(2N), ω_l=2 sin(θ_l/2) and the pencil is K−ω_l²M. M4.22 records different identifiability results under those two choices. F8 also varies the masses in a fixed chain or varies a single joint under equal end forcing. Equal eigenvalue lists and equal forced responses each need their own comparison.

**F9 and the F7 appendix** — F9 uses the unnormalized discrete Fourier transform. Its rectangular block has K columns and L rows out of M. The excess p=L−K counts added samples. In M4.87–89 the grid has N sites, two candidate signals differ on at most d=2k sites, and L denotes the inverse norm. Conjugate completion of k complex measurements supplies d Fourier powers, as detailed in M4.31. The norm bound concerns linearized quadrature data.

**F10** — At h=1/2 the sign x=±1 gives the sheet matrix [[2,x],[x,2]]/√3. The gap matrix is diagonal with entries exp(−iθ) and exp(iθ), so the relative round-trip factor is z=exp(2iθ). With the product mapping right amplitudes to left amplitudes and no wave incident from the right, transmission is 1/M₁₁ and reflected amplitude is M₂₁/M₁₁. Taking only the magnitude squared loses the relative phase used in M4.7. See A/REPORT.md lines 34–64 for the convention.
