# Approximate uniformity, exact mixing and the last digit

Sean Brady  
December 26, 2026

## Abstract

A random walk can be close to uniform long before it becomes exactly uniform. At the step that makes the probabilities equal, the fractional digits needed to store them can drop by nearly the whole length of the walk. On a ring of m=3^a sites, draw a fresh list of three independent uniform jumps at each time. Freeze the lists and start the walker at zero and let it choose independently and uniformly among each list’s entries. The distribution passes through total variation distance 1/e near step `a` as `a` grows, but reaches exact equality only on the scale m². Just before equality, almost one ternary fractional digit per step is still needed. The next step reduces that to exactly `a` digits.

Throughout, p denotes a prime and logs are natural. Total variation distance is half the sum of absolute differences between corresponding site probabilities. The cumulative distribution function (CDF) of the exact mixing time gives the probability, over schedules, that the walk has become exactly uniform by a given step.

A menu is the list of permitted translations at one time. Entries may repeat. A Fourier direction survives when its Fourier coefficient remains nonzero after the indicated steps. Grouping directions that reduce to the same one modulo p gives a chart. All menus are sampled with replacement. Uniformity refers to the distribution conditional on the menus. Storage means the least common fractional scale of all probabilities.

## How the pattern appeared

On a nine-site ring a walker choosing left, stay or right equally needs eight fractional ternary digits to store its entire distribution after ten steps (10 minus the two cancellations at steps 5 and 8). The eighth step costs no additional digit. The same savings occur even if the stride changes every step among units modulo nine.

## Discovery

Starting with one path at zero, adding neighboring counts and the current count gave first common factors of three at steps 5, 14 and 41 for rings of 9, 27 and 81 sites. Successive factors arrived every 3, 9 and 27 steps respectively. The five- and twelve-site controls showed no factors.

## Exact rule

Let m=3^a with a≥2, q=m/3, e=2q. Start at any point. At each time choose uniformly among three prescribed translations representing all three residues modulo three. Choices are independent and the schedule is fixed. Then the common 3-adic valuation of all endpoint counts (minimum over endpoints) is

    t = max(0, floor((2n-q)/e)).

The least scale is n−t since probabilities have denominator 3^n. At every n with 2n=m−1+te, every endpoint count divided by 3^t is congruent to (−1)^t modulo three.

### Derivation

Encode counts in Z[x]/(x^m−1), and put y=x−1. Changing bases is integral and invertible. Assign 3 weight e and y weight one, adding weights on products. In the reduction
y^m = −sum_{j=1}^{m−1} binom(m,j)y^j
only j=q preserves weight, with leading term −3y^q modulo higher weight. Indeed binom(m,j)=(m/j)binom(m−1,j−1), and (1+y)^(m−1) has alternating coefficients modulo three by Frobenius. Hence j=q,2q have valuation one and the others at least two. At j=q the unit is 1 modulo three.

Each step polynomial has constant 3, linear coefficient divisible by three and quadratic coefficient 1 modulo three by the residue condition. Its unique lowest term is y². The starting monomial has lowest term 1. Thus the product has unique leading term y^(2n). Reduction repeatedly lowers its exponent by e, leaving (−3)^t y^(2n−te) plus strictly higher weight. Every reduced exponent lies below m, so valuation less than t would have weight at most (t−1)e+m−1 < 2n when t>0. The leading coefficient realizes equality in valuation. At the stated special times higher weight forces divisibility by another three, and y^(m−1) equals the all-ones vector modulo three. This also explains why the savings recur.

For the original unit walk and m with a nontrivial prime-to-three part, y^(2n) times a monomial is nonzero modulo (3,x^m−1), since x^m−1 has a factor coprime to y of positive degree. Thus the least scale remains n. For m=3 uniformity holds after one step and the scale stays one.

## General solution for arbitrary menus, including repeated destinations

For any prime p and m=p^a, allow each independent step to have its own list of p equally likely displacements, with repetitions. The following algorithm returns the exact minimal fractional base-p scale of the entire distribution. It uses only the lists, without constructing the walk.

1. If m=1 return zero. Put q=m/p. If some list is a full coset of the subgroup of order p (mod m), return one plus the result for **all** lists projected modulo q. This follows because convolution makes probabilities equal on each fiber, each a p-th of its projected mass.
2. Discard deterministic lists, which translate only. Let N count the remaining lists. For each, let b be the largest p-power dividing m and every pairwise difference in the list. Subtract a common displacement and divide by b. Form the histogram polynomial H with one monomial for each resulting residue modulo p, including multiplicities. Let r be its order of vanishing at 1 over F_p. Set D=sum b r over lists.
3. Return N−max(0,floor((D−q)/((p−1)q))).

Indeed H is nonzero since the list has split and has p entries. Its order lies between 1 and p−1, reaching p−1 exactly for uniform residues by the identity (X−1)^(p−1)=1+…+X^(p−1) modulo p. Frobenius gives the first surviving y degree br since higher powers beyond the residue digit affect only degree bp and above. This degree is strictly below e=(p−1)q by step 1. Thus coefficients divisible by p cannot interfere at leading weight. The preceding binomial reduction works verbatim with weight e on p, using ord_p binom(m,j)=a−ord_p(j) and the unique weight-preserving index q with unit 1. The lowest product coefficient now carries the product of the leading units. This establishes the formula including p=2 and N=0.

A consequence for randomization design is exact uniformity iff each level b=1,p,…,p^(a−1) occurs with uniform first split in some list. A primitive m-th root evaluates a uniform distribution to zero. A list vanishes there only if its degree <m polynomial is divisible by the cyclotomic polynomial 1+X^q+…+X^((p−1)q). The quotient has degree below q, so the p blocks coincide, forcing one full coset. Recurse on the projection. Conversely successive cosets suffice.

### Finite verification

For p=3, r is the number of occupied first-split residues minus one. Exact count convolution independently checked the algorithm using exact rational conversion at the predicted scale, requiring singleton intervals and a numerator indivisible by three for positive scale. Exhaustive translated unordered menus and unordered schedules gave 252, 16,215 and 71,631 cases at (m,N before discarding)=(3,5),(9,3),(27,2). Seed 104 added 60 schedules of length 100 at each of 9,27,81,243. All passed. 

## Two clocks for random mixing

Now sample every displacement of every menu independently uniformly on the ring, once, then examine the conditional distribution given these menus. Averaging the walk itself over environments would erase the phenomenon in one step. For m=3^a the distance to uniform drops through 1/e near a steps. Exact equality takes order m² steps. During most of this gap even an extremely well mixed distribution can still need almost one extra ternary digit per step.

### The first clock works on every finite Abelian group

In fact let each menu have fixed size h≥3 and take any sequence of finite Abelian groups of orders m tending to infinity. Let W=h^n, W/m→λ in (0,∞). The fraction of sites reached by exactly j choice words tends in probability to exp(−λ)λ^j/j! for each fixed j. Total variation distance therefore tends in probability to

    exp(−λ) λ^floor(λ) / floor(λ)! .

At m=3^a, n=a+c, λ=3^c. The outside regimes follow from support size (distance ≥1−W/m) and pairwise independence of distinct word endpoints (expected distance ≤sqrt((m−1)/W)/2 by Cauchy–Schwarz). Thus the transition has bounded step width.

**Counting argument.** Take one or two independently uniform test sites, independent of all menus. Calculate a fixed joint factorial moment of their word counts, of total order k. Its tuples are ordered words distinct within each site. A word imposes a row equation on independent uniform group elements, one coefficient 1 per time block at the chosen letter and a −1 in its test-site column. If the k rows have full rank modulo every prime dividing m, the equations hold with probability m^(−k). Indeed on each primary component a minor with unit determinant gives a surjection. If the minimum rank is r, the same argument with r rows (possibly different per prime) gives an upper bound m^(−r).

For r<k there are only O_k((h^r−1)^n) tuples at that rank for fixed h. Choose a prime realizing the minimum rank, r basis rows and coefficients expressing each remaining row. Even when the primes vary, only finitely many **patterns** matter. Each expression maps the h^r possible basis letters in a block to a letter or failure according as the linear combination of unit vectors is a unit vector or not. The same maps apply in every block. A map defined everywhere must be a projection. Putting every letter equal forces coefficient sum 1. Separating any one input from the rest forces its coefficient to be 0 or 1. Two nonzeros would give two distinct coordinates equal to 1 by sending all other letters to a third letter. A projection forces duplicate words with identical test-site label by the last columns, forbidden here. Thus at least one input pattern is excluded in each block. This counting bound is uniform in the group. It also explains the restriction h≥3.

Deficient tuples consequently contribute o(1), and the full-rank tuples contribute λ^k. Joint factorial moments converge to those of independent Poisson variables, which determine their distribution by finite exponential moments. One test site gives the expected empirical frequency and two give its second moment, hence concentration. Total variation is the site average of (1−count/(W/m))_+, a bounded function with only finitely many contributing counts. Summing the Poisson probabilities telescopes to the displayed expression.

### Exact equality clock and digit cost

For general prime p=h and m=p^a, a random menu first splits uniformly at digit j counted from zero with probability

    u_j = (p!/p^p) p^(−(p−1)j),   0≤j<a.

All entries must agree below digit j and take all distinct values there. These events are disjoint. Thus perfect mixing time T is exactly a coupon collection time with these unequal probabilities and a null outcome. For n=floor(t m^(p−1)), t>0,

    Pr(T≤n) → product_{l≥0} (1−exp(−t (p−1)! p^((p−1)l))).

Indeed the top finitely many digits have asymptotically independent Poisson occurrence counts by the multinomial generating function. The probability of missing any deeper digit is bounded by the sum of exp(−n u_j) there, uniformly tending to zero as the truncation grows.

At this same time the minimal scale divided by n differs from the indicator of T>n by a quantity tending to zero in probability. On perfect mixing it is a/n. Otherwise, except on the preceding small tail event, projection stops after a bounded number of levels. For each such projected size M, the expected deterministic fraction is M^(1−p). The expected degree per original step (assign zero to deterministic lists) is at most (p−1) sum_{j<log_p M} p^((2−p)j), by the probability of agreement below j. This is o(M). Markov’s inequality and a union bound over the bounded projections make the savings fraction vanish by the general rule. This argument also applies at n proportional to m^(p−1) for p=2. In particular, for ternary menus at a fixed positive multiple of m² the scale has two sharply separated regimes despite vanishing total variation.

### Data

Exact integer convolution with seed 104, rational distances and 128-trit exponential evaluation give the table. Subtracting the first menu entry translates the answer and leaves two independent uniform offsets. For m=531441 the 32-schedule means and limiting values were as follows (truncated).

| c | −2 | −1 | 0 | 1 | 2 | 3 |
|---|---|---|---|---|---|---|
| sample | .894675 | .716663 | .366392 | .224389 | .132338 | .076874 |
| limit | .894839 | .716531 | .367879 | .224041 | .131755 | .076539 |

The displayed decimals truncate exact rational sample means. The asymptotic argument above supplies the limit independently of the sample.

Related work includes [cutoff for random Abelian Cayley graphs](https://arxiv.org/abs/2102.02809), where a random generating set is reused. Here the environment supplies a fresh independent menu at each time. The weighted reduction is related to [Wilson-type periodic function degree and divisibility bounds](https://www.diambri.org/CWAK-015.pdf).

### Sharp binary boundary

For h=2 the same empirical Poisson conclusion holds **iff** |2G|→∞, where 2G is the image of doubling. For odd primes the projection argument still works since sending two nonzero inputs together to the second letter gives coefficient 2, impossible. For rank r attained in characteristic two discard the negligible tuples missing a basis input pattern. If every pattern appears, a dependent row is parity of an odd subset of basis rows (sum the site columns). The subset has at least three members since duplicates are forbidden. Select the first-letter column of the all-first block, and the second-letter columns for each singleton switch. These give respectively a column of ones and all r unit columns on the basis. Use the latter as pivots. The second-letter column at a double switch of two subset members has residual −2 on the dependent row after eliminating the basis. Thus the basis equations cost m^(−r), and the extra equation costs at most 1/|2G| by conditioning on all other free variables. This disposes of the remaining O_k(W^r) tuples.

Conversely on a subsequence with bounded |2G| the quotient G/2G is a binary vector space of dimension d with n−d bounded. Modulo 2G the endpoints lie in an affine translate of the span of n independent uniform differences. For any fixed large L, with probability bounded away from zero the first d−L differences are independent and the remaining n−d+L all fall in their span. The probability is product_{i=0}^{d−L−1}(1−2^(i−d)) times 2^(−L(n−d+L)). At least 1−2^(−L) of the sites are empty then, exceeding exp(−λ) for sufficiently large L. The same event precludes the stated TV limit by choosing L larger if necessary.

### A second resolution of the digit law

For p=3 let J be the number of top consecutive levels collected before the first missing level. At the m² clock, off the perfect event, the savings n minus scale, divided by n/m, differ from (5/2)3^J by a quantity tending to zero in probability (intersect the error event with T>n). Indeed at a fixed projection M=m/3^j, first splits at digit i have probabilities 9^(−i) times 2/3 for two occupied residues and 2/9 for three. The mean degree tends to (2/3+4/9)/(1−1/3)=5/3 and the second moment is O(log M). Thus the sample mean concentrates. Deterministic steps have probability M^(−2) and contribute negligibly at this normalization. Substitute in the scale formula with e=2M/3, then truncate J using the coupon tail. This predicts a discrete ladder of savings within the high-cost regime.

### Fluctuations around a savings level

For fixed j, conditional on J=j, n=floor(t m²), the centered savings

    ((n−scale) − 5n/(2M))/sqrt(a),   M=m/3^j,

converge in law to a mean-zero Gaussian of variance (7/2)t 9^j. Here the event J=j has positive limiting probability. To see this, define the projected single-menu degree X even for full cosets, zero for deterministic menus. The digit probabilities above give E X=(5/3)(1−1/M) and E X²=(14/9)(a−j). In the sum of n such degrees, a single centered term is O(M), negligible against sqrt(n a). Thus the bounded triangular array satisfies Lindeberg’s condition. Independence of the Gaussian limit from the top coupon restrictions follows by resampling all menus whose first split is at or above digit a−j−1 (including deterministic menus). Generate their indicators and exceptional values first, and an independent stream of ordinary menus conditional on splitting below this threshold. Fill exceptional slots from that ordinary stream for the comparison sum. The expected number of exceptional slots is n(3/M)^2=O(1), so the change is O_P(M), negligible at scale sqrt(n a). The filled sum is independent of J=j, which is fixed by exceptional slots. This transfers the same limit to the conditional sum. Finally multiply by 3/(2M), noting that deterministic step counts, the floor, j and the centering correction are all O_P(1). The variance follows. The logarithmic factor in the unscaled variance comes from equal contributions to E X² from every digit.

### Testing the savings predictions

The sample sizes were 1024, 65536, 16384 and 2048 for a=5,7,8,9 respectively. Seed 104+a, t=1/100. Each uniform integer in [0,m²) chooses a first-split category by its exact multiplicity after translating the first entry to zero, including one deterministic outcome. This samples independent menus directly at the level needed by the theorem. The output columns give a, schedules, n, J (a for perfect), frequency, mean normalized savings, its 64-trit decimal enclosure and exact population variance within the sample. At a=5 the J=0 mean was 2.07903 and J=1 gave 6.96050, illustrating the visible rounding correction when n/m is only about 2.43.

Larger samples are complete. Each entry is sample mean normalized savings truncated to five decimals, with schedule count in parentheses. The last column counts exactly mixed schedules separately.

| a | J=0 | J=1 | J=2 | perfect |
|---|---|---|---|---|
| 7 | 2.45292 (64224) | 7.43739 (1114) | 22.29621 (36) | 162 |
| 8 | 2.48434 (16069) | 7.47887 (260) | 22.43561 (17) | 38 |
| 9 | 2.49472 (2005) | 7.49295 (37) | 22.46355 (2) | 4 |
| predicted limits | 2.5 | 7.5 | 22.5 | |

The deepest observed pre-mixing class has just two cases at a=9. The concentration claim follows from the degree calculation, independently of sample sizes.

## A single step erases nearly the entire denominator

Let K_n denote minimal scale. In the random ternary model K_(T−1)/T tends to 1 in probability, yet K_T=a exactly. Thus a distribution already arbitrarily close to uniform typically loses almost its entire storage precision at the last step. This is a statement at a random stopping time.

To justify it, first restrict T to [δm²,Cm²]. The omitted probability can be made arbitrarily small by the product law. With similarly high probability, all but a fixed top L levels have arrived by floor(δm²)−1 using the same coupon tail. At T−1 projection stops within those L levels. For each of these finitely many projections bound both deterministic counts and total degree by their nonnegative sums up to ceil(Cm²). Their expectations are respectively O(1) and O(m²) at fixed L. By the scale formula the savings are O_P(m), negligible against δm². This avoids conditioning the independent-menu calculation on the stopping time. The TV distance at T−1 tends to zero by monotonicity under convolution and the pairwise bound at floor(δm²)−1.

As a concrete deterministic example, use m=9 and 1000 menus (0,1,2). At that point K=1000−floor((2000−3)/6)=668. The next menu (0,3,6) completes uniformity, dropping K to 2 in one step. One can therefore have an exact sampling shortcut even after a long irregular history, by supplying the missing digit menus.

**Beyond cyclic groups.** For groups with several cyclic factors, how can the remaining cost of perfect randomization be read from the menus without listing all points? The Poisson calculation still applies, while the single cyclic chain of digit levels used by the exact algorithm has changed.
