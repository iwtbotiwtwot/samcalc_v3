# TWO | When does a random walk become exactly uniform?

A random walk can be close to uniform long before it becomes exactly uniform. At the step that makes the probabilities equal, the fractional digits needed to store them can drop by nearly the whole length of the walk. On a ring of m=3^a sites, draw a fresh list of three independent uniform jumps at each time. Freeze the lists and start the walker at zero and let it choose independently and uniformly among each list’s entries. The distribution passes through total variation distance 1/e near step `a` as `a` grows, but reaches exact equality only on the scale m². Just before equality, almost one ternary fractional digit per step is still needed. The next step reduces that to exactly `a` digits.

Changing the group while keeping the same number of sites leaves the approximate profile unchanged and radically alters the exact clock.

| Geometry of the m sites | Typical time to exact uniformity | Transition |
|---|---|---|
| One ring, m=3^a | order m² | unequal coupons |
| a ternary coordinates | a log(3)/log(9/7) to leading order | bounded step width |
| One 9-cycle and a−2 ternary coordinates | 9(a−2) log(3)/log(9/7) | Gaussian width of order sqrt(a) |

Throughout, p denotes a prime and logs are natural. Total variation distance is half the sum of absolute differences between corresponding site probabilities. The cumulative distribution function (CDF) of the exact mixing time gives the probability, over schedules, that the walk has become exactly uniform by a given step.

A menu is the list of permitted translations at one time. Entries may repeat. A Fourier direction survives when its Fourier coefficient remains nonzero after the indicated steps. Grouping directions that reduce to the same one modulo p gives a chart. The route from calculation to general result begins below with a small cancellation. For immediate use, **General solution** gives an exact storage algorithm, **Two clocks** gives the distance profile, **The full rank–exponent transition** and **One longer factor** give the exact clocks, and **Exact finite algorithm** computes probabilities on up to 2^66 sites using only rank counts. All random environments here sample with replacement. Uniformity refers to the full conditional probability distribution, and storage means least common fractional scale for its entries, independent of any compressed representation of the menus.

### Four results to use directly

* **Finite probability bounds.** For independent uniform p-entry menus on any finite Abelian p-group, the section Arbitrary finite Abelian p-groups gives two scalar recursions for every step count. On 2^130 sites in four levels they bound the chance of perfect mixing by 5% from above at step 1309 and 95% from below at step 1411. See hierarchy.py and normalize.py. The section on the ordinary mean gives a necessary and sufficient criterion for when an estimate based on the ordinary mean gives the correct leading time.
* **Sampling design.** On a cyclic group of order p^a with p choices per menu, a schedule mixes perfectly precisely when every digit appears as the first varying digit of some menu with all digit values represented. The rule also gives a minimum-length completion by appending one pure digit menu for each missing level. Each new menu can supply at most one missing level.
* **A finite warning about averages.** On two 9-cycles with 999 additional ternary coordinates, 40,982 menus give exact uniformity with probability above 99%, although the expected number of surviving primitive Fourier directions exceeds 5.54×10^32. To reproduce, see Exact finite thresholds, bracket.py and rare.py. The key is to group directions by which menus can affect them, then cap each conditional probability at one before averaging.
* **A resolved oscillation.** At the boundary between the two mixing mechanisms in groups of 9-cycles and ternary coordinates, a coefficient of the first correction has range about 2.806×10^(−18). Direct summation and a Fourier calculation agree. See A periodic effect and harmonic.py. For binary groups the corresponding transition constant reduces to an infinite product with a unique minimum at √2.

For every new calculation the file `samcalc_v2_1.py` is the unchanged copy of `../../reading/01_samcalc_v2_1.py`. Run all commands from TWO. `explore.py` prints the resolved file path and SHA-256 on each import. The scripts use arbitrary integers, samcalc Fraction and grid balls for certification. Random menu simulations use Python integer sampling only. The clocks, thresholds, periodic correction and product derivations can be checked algebraically without simulation. The index in RESULTS_INDEX.md maps findings to exact artifact paths.

### Short replay guide

| Question | First file to run with python3 -B | What to inspect |
|---|---|---|
| Why do digits vanish? | explore.py, then verify.py | discovery.txt and verify.json |
| What can an observer distinguish? | profile.py | profile.log |
| How long to perfect equality? | directions.py or binary.py | directions.json or binary.json |
| Why can the mean mislead? | bracket.py, early.py and rare.py | bracket.log, early.log and rare.log |
| How small is the periodic effect? | ripple.py, then harmonic.py | ripple.log and harmonic.log |
| What is the binary transition constant? | theta.py | theta.log |
| What if many cyclic sizes coexist? | directions.py and binary.py before hierarchy.py, then normalize.py and prefix.py | hierarchy.log, normalize.log and prefix.log |

The listed logs already contain the outputs. Scripts that write JSON use fixed filenames. For an independent replay without replacing these receipts, copy the scripts together into a fresh folder and redirect stdout to the indicated log names. The long schedule samples are optional for reproducing the algebraic results.

## How the pattern appeared

On a nine-site ring a walker choosing left, stay or right equally needs eight fractional ternary digits to store its entire distribution after ten steps (10 minus the two cancellations at steps 5 and 8). The eighth step costs no additional digit. The same savings occur even if the stride changes every step among units modulo nine.

## Discovery

Starting with one path at zero, adding neighboring counts and the current count gave first common factors of three at steps 5, 14 and 41 for rings of 9, 27 and 81 sites. Successive factors arrived every 3, 9 and 27 steps respectively. See `python3 -B explore.py` and discovery.txt. The five- and twelve-site controls showed no factors.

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

### Reproduction

Run `python3 -B verify.py > verify.log`. See verify.json for the samcalc receipt. For p=3, r is the number of occupied first-split residues minus one. Exact count convolution independently checked the algorithm using TernaryBall.from_fraction at the predicted scale, requiring singleton intervals and a numerator indivisible by three for positive scale. Exhaustive translated unordered menus and unordered schedules gave 252, 16,215 and 71,631 cases at (m,N before discarding)=(3,5),(9,3),(27,2). Seed 104 added 60 schedules of length 100 at each of 9,27,81,243. All passed. Loaded engine path in verify.log, SHA-256 d2f46b7392461fd415758419e5686865977ac95ed91f77d44e17c6490cc72480, copied unchanged from reading 01. No float arithmetic in the calculation.

## Two clocks for random mixing

Now sample every displacement of every menu independently uniformly on the ring, once, then examine the conditional distribution given these menus. Averaging the walk itself over environments would erase the phenomenon in one step. For m=3^a the distance to uniform drops through 1/e near a steps. Exact equality takes order m² steps. During most of this gap even an extremely well mixed distribution can still need almost one extra ternary digit per step.

### The first clock works on every finite Abelian group

In fact let each menu have fixed size h≥3 and take any sequence of finite Abelian groups of orders m tending to infinity. Let W=h^n, W/m→λ in (0,∞). The fraction of sites reached by exactly j choice words tends in probability to exp(−λ)λ^j/j! for each fixed j. Total variation distance therefore tends in probability to

    exp(−λ) λ^floor(λ) / floor(λ)! .

At m=3^a, n=a+c, λ=3^c. The outside regimes follow from support size (distance ≥1−W/m) and pairwise independence of distinct word endpoints (expected distance ≤sqrt((m−1)/W)/2 by Cauchy–Schwarz). Thus the transition has bounded step width.

**Counting argument.** Take one or two independently uniform test sites, independent of all menus. Calculate a fixed joint factorial moment of their word counts, of total order k. Its tuples are ordered words distinct within each site. A word imposes a row equation on independent uniform group elements, one coefficient 1 per time block at the chosen letter and a −1 in its test-site column. If the k rows have full rank modulo every prime dividing m, the equations hold with probability m^(−k). Indeed on each primary component a minor with unit determinant gives a surjection. If the minimum rank is r, the same argument with r rows (possibly different per prime) gives an upper bound m^(−r).

For r<k there are only O_k((h^r−1)^n) tuples at that rank for fixed h. Choose a prime realizing the minimum rank, r basis rows and coefficients expressing each remaining row. Even when the primes vary, only finitely many **patterns** matter: each expression maps the h^r possible basis letters in a block to a letter or failure according as the linear combination of unit vectors is a unit vector or not. The same maps apply in every block. A map defined everywhere must be a projection. Putting every letter equal forces coefficient sum 1. Separating any one input from the rest forces its coefficient to be 0 or 1. Two nonzeros would give two distinct coordinates equal to 1 by sending all other letters to a third letter. A projection forces duplicate words with identical test-site label by the last columns, forbidden here. Thus at least one input pattern is excluded in each block. This counting bound is uniform in the group. It also explains the restriction h≥3.

Deficient tuples consequently contribute o(1), and the full-rank tuples contribute λ^k. Joint factorial moments converge to those of independent Poisson variables, which determine their distribution by finite exponential moments. One test site gives the expected empirical frequency and two give its second moment, hence concentration. Total variation is the site average of (1−count/(W/m))_+, a bounded function with only finitely many contributing counts. Summing the Poisson probabilities telescopes to the displayed expression.

### Exact equality clock and digit cost

For general prime p=h and m=p^a, a random menu first splits uniformly at digit j counted from zero with probability

    u_j = (p!/p^p) p^(−(p−1)j),   0≤j<a.

All entries must agree below digit j and take all distinct values there. These events are disjoint. Thus perfect mixing time T is exactly a coupon collection time with these unequal probabilities and a null outcome. For n=floor(t m^(p−1)), t>0,

    Pr(T≤n) → product_{l≥0} (1−exp(−t (p−1)! p^((p−1)l))).

Indeed the top finitely many digits have asymptotically independent Poisson occurrence counts by the multinomial generating function. The probability of missing any deeper digit is bounded by the sum of exp(−n u_j) there, uniformly tending to zero as the truncation grows.

At this same time the minimal scale divided by n differs from the indicator of T>n by a quantity tending to zero in probability. On perfect mixing it is a/n. Otherwise, except on the preceding small tail event, projection stops after a bounded number of levels. For each such projected size M, the expected deterministic fraction is M^(1−p). The expected degree per original step (assign zero to deterministic lists) is at most (p−1) sum_{j<log_p M} p^((2−p)j), by the probability of agreement below j. This is o(M). Markov’s inequality and a union bound over the bounded projections make the savings fraction vanish by the general rule. This argument also applies at n proportional to m^(p−1) for p=2. In particular, for ternary menus at a fixed positive multiple of m² the scale has two sharply separated regimes despite vanishing total variation.

### Data

`python3 -B profile.py > profile.log` uses seed 104, exact integer convolution, samcalc Fraction distances and native_exp at 128 trits for the limit. Subtracting the first menu entry translates the answer and leaves two independent uniform offsets. For m=531441 the 32-schedule means and limiting values were as follows (truncated).

| c | −2 | −1 | 0 | 1 | 2 | 3 |
|---|---|---|---|---|---|---|
| sample | .894675 | .716663 | .366392 | .224389 | .132338 | .076874 |
| limit | .894839 | .716531 | .367879 | .224041 | .131755 | .076539 |

The log records exact sample means and variances, with decimal enclosures for arithmetic only. The asymptotic argument above supplies the limit independently of the sample.

Related work includes [cutoff for random Abelian Cayley graphs](https://arxiv.org/abs/2102.02809), where a random generating set is reused. Here the environment supplies a fresh independent menu at each time. The weighted reduction is related to [Wilson-type periodic function degree and divisibility bounds](https://www.diambri.org/CWAK-015.pdf). No priority assertion is needed for the calculations.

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

Run `python3 -B ladder.py a N` for (a,N)=(5,1024),(7,65536),(8,16384),(9,2048), redirect to ladder{a}.log. Seed 104+a, t=1/100. Each uniform integer in [0,m²) chooses a first-split category by its exact multiplicity after translating the first entry to zero, including one deterministic outcome. This samples independent menus directly at the level needed by the theorem. The output columns give a, schedules, n, J (a for perfect), frequency, mean normalized savings, its 64-trit decimal enclosure and exact population variance within the sample. At a=5 the J=0 mean was 2.07903 and J=1 gave 6.96050, illustrating the visible rounding correction when n/m is only about 2.43.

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

**Question leading to the next calculation.** For groups with several cyclic factors, how can the remaining cost of perfect randomization be read from the menus without listing all points? The Poisson calculation still applies, while the single cyclic chain of digit levels used by the exact algorithm has changed.

## Changing the group changes the exact clock

The preceding question has a direct answer for fixed exponent and growing dimension. Take G=(Z/QZ)^d, Q=p^b fixed, and independent uniform p-entry menus as before. A primitive direction is a linear form with a unit coordinate, up to multiplication by a unit. Define

    L=(Q^d−(Q/p)^d)/(Q−Q/p),  u=(p−1)!/Q^(p−1),  S=L(1−u)^n.

Except for Q=2, along any sequence d→∞ with S→s finite and positive, the probability of exact uniformity after n steps tends to exp(−s). For S→0 it tends to one and for S→∞ to zero. Thus the exact clock is now within bounded fluctuations of log L / (−log(1−u)), linear in dimension. Contrast the same cardinality ternary groups of size 3^a. The vector space has exact mixing near a log(3)/log(9/7), while the ring takes order 9^a steps. Both have the same approximate profile near step `a` as `a` grows.

**Criterion and calculation.** Uniformity is equivalent to vanishing of every nontrivial Fourier coefficient by finite Fourier inversion. For a character of order P=p^i, evaluate its underlying surjective form modulo P. The cyclotomic argument above says a menu kills this coefficient exactly when its projected entries form a full order-p coset. This happens with probability (p−1)!/P^(p−1) by choosing the first entry then permuting the others in the coset. Multiplication by a unit leaves the test unchanged. In particular the expected number of surviving primitive directions is S. All lower orders together contribute o(1) at the critical window by a union bound, since their direction counts are at most P^d and survival probabilities strictly smaller.

**Counting surviving directions without overcounting lifts.** Write w=1−u. Let I_k count ordered surviving k-tuples independent modulo p. Their expected number tends to s^k since independent tuples are asymptotically L^k (avoid bounded spans in F_p^d) and their projections are independent by a unit minor. It suffices to bound extensions by a distinct direction dependent modulo p, even when that direction has many lifts.

Fix such an independent tuple and use its projections as the first k coordinates by a change of basis. Write the additional form as α·x+β·y using the remaining coordinates y. Its tail has image of size R=p^l<Q. There are O_{k,Q}(R^d) choices because all tail coefficients belong to that subgroup. Some α coefficient is a unit. Given survival of the first k forms in one menu, their projected lists are independent uniform nonkilling lists.

If R>1, freeze all but one unit-coefficient list and the tail. To kill the extra form, the resulting p entries must agree modulo Q/R before adding the independent tail. For an unrestricted remaining list this agreement costs (R/Q)^(p−1) in probability. Under this agreement the remaining list itself kills its own character with probability at most v=(p−1)!/R^(p−1), by counting completions inside the prescribed residue classes. Conditioning on its survival thus leaves agreement probability at least (R/Q)^(p−1)(1−v)/w. Given agreement, independent uniform tail entries within the subgroup kill with probability v. Consequently the extra survival probability per menu is at most

    1−u(1−v)/w < w^(l/b).

Indeed v≤2^(−l)≤1/(l+1) since (p−1)!/p^(p−1)≤1/2, and l/b≤l/(l+1). Integrating the derivative of x^(l/b) from w to 1 gives 1−w^(l/b)<(l/b)u/w. Raising to n beats R^d since Q^d w^n stays bounded and n tends to infinity.

For R=1 the extra direction is a combination with at least two nonzero coefficients, one a unit. It has a fixed positive probability of being killed while the basis survives. For odd p split a target list of all order-p subgroup elements into two lists, one containing just the first nonzero entry and zeros elsewhere, the other containing the rest. Lift these through the two nonzero coefficients, using zero for zero. Both have repetitions, so survive. For p=2 and Q≥4 use normalized target difference Q/2. If the second coefficient has image larger than two, take a contribution distinct from 0,Q/2 there and supply the remainder through the unit, neither input difference being Q/2. If its image has size two, take an odd input there and zero through the unit. All other lists may be zero. Thus the bounded number of such extensions contributes o(1).

For clarity, let Z count all surviving primitive directions and B_k count the dependent extensions just bounded. Then I_k(Z−k)=I_{k+1}+B_k with E B_k→0. Hence E[I_k 1_{Z>A}]≤E[I_{k+1}+B_k]/(A−k) for A>k. On Z≤A any dependence among distinct survivors requires some B_j>0 for j<A by taking a maximal independent subset. This event has vanishing probability. Tightness follows from E Z→s, and truncating at fixed A then taking A→∞ gives factorial moments s^k for every subsequential limit. They determine Poisson(s). This argument avoids assuming that high moments of dependent clusters vanish. The two outside regimes follow by monotonicity and bracketing with integer times having S in a bounded interval arbitrarily near zero or arbitrarily large, taking subsequences as needed.

For Q=2 exact mixing means the n binary differences span F_2^d. Its probability is zero below d and product_{i=0}^{d−1}(1−2^(i−n)) otherwise by counting independent rows. Here the combination of two surviving differences necessarily survives, explaining the exception.

### Exact finite census

Run `python3 -B directions.py > directions.log`. The script translates each menu so its first entry is zero, enumerates every remaining choice, and stores a bit mask for every character direction it kills, including lower orders. Intersect the surviving sets across steps, combining equal masks by integer multiplicity. In `directions.json` each row records n, occupied mask count, exact probability of an empty surviving set, exact mean surviving primitive directions, and a 96-trit native_exp enclosure for exp(−S) converted to decimal bounds. Every mean matched S through steps 9,22,20,120 respectively for the following groups. Representative values below use truncation. The comparison column is a limiting formula evaluated at finite S and carries no finite-size error bound.

| Q | d | n | exact probability (decimal) | exp(−S) |
|---|---|---|---|---|
|2|3|3|21/64|.416862|
|4|2|7|235935/524288|.448923|
|3|3|10|.337407|.348830|
|9|2|99|.374828|.364282|

The binary vector space row illustrates the rank exception. All computations used reading 01 directly. The controls here are local calculator checks. No Duck controller tasks were submitted, so there are no control_outcome fields.

## The full rank–exponent transition for equal cyclic factors

In fact the preceding exact-clock theorem holds for **every** sequence with p fixed, d≥2, Q=p^b>2 and Q^d→∞. In particular two long cyclic factors already change the unequal coupon law into an extreme-value law. For fixed d≥2 and growing Q the central time is asymptotic to (d−1)Q^(p−1) log Q/(p−1)!, compared with order Q^(p−1) for one factor. At n=floor((log L+x)/(−log(1−u))) the limiting CDF is exp(−exp(−x)) when Q grows.

Here is the uniformity argument. It suffices to treat Q→∞ at S→s in (0,∞). Write L=C_d Q^(d−1) with 1≤C_d≤2. Lower-order characters have at most L directions per order and per-menu kill probability at least 2u. Their total expected survivors are at most b L w^(2n)=O(b/L). Also n u=(1+o(1))log L. Use two overlapping methods depending on d.

### At most b² coordinates

For two distinct primitive directions A,B, in coordinates starting with A write B=αA+β·y and let R be the image size of β·y. Then p≤R≤Q and given that A is killed, B is killed with probability at most (p−1)!/R^(p−1). This follows by counting possible coset completions in the shifted tail subgroup. Geometrically R≤p^h<Q exactly when the directions agree up to a unit modulo Q/p^h. This follows by reducing the coefficients in this coordinate system. Thus agreement defines equivalence classes, each containing (p^h)^(d−1) directions by normalizing a unit coordinate to one.

Take H=p^floor(sqrt(b)). For fixed k, tuples in distinct classes at R≤H have one-menu probability of any kill between ku−binom(k,2)u(p−1)!/H^(p−1) and ku. Since log L=O(b³), both n u/H^(p−1) and n u² tend to zero. Their joint survival probability is (1+o(1))w^(kn) uniformly. There are asymptotically L^k such ordered tuples.

For tuples with c<k classes use one representative per class plus one additional member of a repeated class. That pair has union kill probability at least 3u/2, since (p−1)!/p^(p−1)≤1/2. All intersections across classes cost O_k(u/H^(p−1)) in total. Hence survival is at most L^(−c−1/2+o(1)), whereas the tuple count is O_k(L^c H^((d−1)(k−c)))=L^(c+o(1)). Their contribution vanishes. Ordinary factorial moments now give the Poisson law even for d=2.

### More than b² coordinates

Return to independent tuples and dependent extensions. The bound on the number of extensions of tail size R is now Q^k R^d. For l≥1 the preceding conditional survival bound raised to n is at most exp(−(1−v)(log L−log S)), since u/w≥−log w. Uniformly for 1≤l<b and large b, 1−v−l/b≥1/(2b). Indeed for l≤b/2 use v≤2^(−l), separating l=1, and above b/2 the exponential is smaller than 1/(2b). The sum over these l is therefore O_k(b Q^(k+1) p^(−d/2)), tending to zero.

For R=1 the earlier positive probability needs a uniform bound. Condition first on the additional form killing. Every basis list other than a chosen unit-coefficient pivot retains its uniform marginal since the pivot can supply any required sum. The pivot list itself, given the extra list, varies uniformly entrywise over shifted subgroups of size at least p from the other nonzero coefficients. Its kill probability is at most 1/2 by the same completion count. By the union bound, the probability of extra kill conditional on all basis lists surviving is at least u(1/2−(k−1)u), hence at least u/3 eventually. Even after multiplying the resulting survival bound exp(−nu/3) by Q^k the contribution vanishes. This completes the independent-tuple argument uniformly. The outside regimes again follow by monotonicity.

These arguments use integer counts and algebra. The finite direction census illustrates the objects, and the uniform estimates supply the growing-parameter conclusion.

## One longer factor produces a Gaussian transition

Consider instead G=Z/Q × (Z/P)^d, with Q>P≥2 powers of the same fixed prime p, and L=P^d→∞. Each step uses a fresh uniform p-entry menu. Set

    α=(P/Q)^(p−1),  v=(p−1)!/P^(p−1),  h=−log(1−v),
    n₀=log L/(αh),   σ²=(1−α)h log L.

For bounded P the exact mixing time has a **Gaussian** profile on the step scale σ/(αh). For growing P there is a transition.

* If σ→∞ then Pr(T≤floor(n₀+xσ/(αh)))→Φ(x), the standard normal CDF.
* If σ→s finite then Pr(T≤floor(n₀+x/(αh)))→E[exp(−exp(−x−sZ))] for Z standard normal. This includes the pure Gumbel case s=0.

For example, with a single Z/9 and d copies of Z/3 the center is 9d log 3/log(9/7) and the transition width is proportional to sqrt(d). With d+1 copies of Z/3 the width stays bounded. The extra digit on just one coordinate changes the profile.

### Why random thinning is exact

Every order-Q character direction has a unique normalized form x+(Q/P)β·y for β in (Z/P)^d. A killing menu must have all x entries equal modulo Q/P. Such an active menu occurs with probability α. Conditional on activity, subtract their common low residue and divide the x entries by Q/P. The resulting first-coordinate list is uniform modulo P, independent of the other coordinates. Thus after n menus the number A of effective trials is binomial(n,α), and the active data have exactly the order-P model restricted to directions (1,β). The trial count and the sequence of active values can be generated independently.

At deterministic active time k with hk−log L bounded, the restricted model has the same Poisson argument as the equal-factor case for P>2. To spell out the restriction, the chart occupies a fraction bounded below of the projective directions in dimension d+1. Independent k'-tuple counts for fixed k' remain asymptotic to L^k' whenever d grows, since chart reductions are uniform on the affine chart over F_p. All upper bounds for dependent extensions still apply to subsets. In small dimension the congruence classes have size H^d and the preceding cluster count is unchanged (use dimension d+1). Thus for growing P the active CDF at hk−log L→z tends to exp(−exp(−z)), and for fixed P>2 the centered active threshold is tight by the outside regimes. For P=2 surviving directions solve a random affine system of k equations in d binary unknowns. For k>d the expected number of solutions is 2^(d−k), and for k<d failure of full row rank has probability ≤2^(k−d) by a union bound over nonzero combinations. The centered threshold is tight here too.

All lower orders are already gone with high probability at the times in the statement. At order Q/p^i there are at most 2L directions, by counting forms and dividing by the number of units, and each has kill probability αv p^((p−1)i). Sum 2L exp(−nαv p^((p−1)i)) over i≥1. The sum tends to zero since nαh~log L and v/h≥1/(2 log 2) for 0<v≤1/2, so even the first exponent exceeds log L by a fixed proportion.

Finally hA−log L has mean αh(n−n₀) and variance asymptotic to σ². The binomial central limit theorem applies since nα→∞ and α≤1/2. In the divergent regime the active threshold is tight and negligible after division by σ. In the finite regime P must grow, so rounding costs o(1) and the active limiting CDF is continuous. Independence or direct conditioning gives the stated Gaussian convolution. This identifies the observable source of the width, namely fluctuation in the number of usable menus.

## Exact finite algorithm for the Gaussian regime

For G=Z/2^b × F₂^d a rank recurrence gives the complete perfect-mixing CDF at finite size. On **2^66 sites** (b=2,d=64), after 128 independent binary menus this probability lies in [0.4673262962,0.4673262963]. The calculation combines 2^8448 equally likely normalized input schedules without evolving a single site distribution at that size.

Normalize each menu by subtracting its first entry, leaving a uniform difference (x,y). Collect y rows in a binary matrix Y. For each i=0,…,b−1 retain rows where 2^i divides x and let z_i be their vector of bits x/2^i mod 2. Uniformity is equivalent to Y having rank d and every z_i lying outside the column space of its retained Y. Indeed characters only on y require rank d. The others, up to an odd unit, have phase x/2^(i+1)+β·y/2 in turns. To kill a character one row must give phase 1/2, requiring divisibility and then a differing bit. A surviving β is exactly a solution of Y_retained β=z_i.

Let C(b,n,r) count n-row inputs satisfying the b bit tests with total Y rank r, for fixed d. Let R(k,j,r) count ways to append k unrestricted y rows at starting rank j ending at r. Start at j and for each row of current rank l give 2^l choices to remain there and 2^d−2^l to rise by one. Then

    C(0,n,r)=R(n,0,r)
    C(b,n,r)=sum_{k=1}^n binom(n,k) 2^((b−1)k) 2^r
                     × sum_j C(b−1,n−k,j) R(k−1,j,r)
    Pr(T≤n)=C(b,n,d)/2^((b+d)n).

To see the factor 2^r, choose the k odd x rows. Even rows after halving handle all remaining bit tests. Add the first odd row to every other odd row over F₂ in the lowest-bit system. This invertible change leaves one right-hand-side 1. The system is inconsistent exactly when that distinguished row belongs to the span of the remaining rows. Thus k−1 rows may increase rank, and the distinguished one has 2^r choices and cannot raise it. If k=0 the lowest test necessarily fails. This also forces n≥b+d.

Run `python3 -B binary.py > binary.log`. The direct control convolves all possible displacements and merges identical exact site-count vectors. It agrees through every step for (d,b,n)=(1,2,7),(2,2,6),(1,3,6),(2,1,6). The terminal probabilities were 24549/32768, 124005/262144, 30345/131072 and 29295/32768. The larger cases in `binary.json` give exact fractions and 96-trit enclosures. At b=2 and n=2d, probabilities for d=8,16,32,64 begin .426176, .444175, .456527, .467326, approaching the Gaussian profile midpoint.

### Relation to subset sums and next direction

For binary menus, subtracting the first translation reduces the process to random subset sums with replacement. [An Erdős problem on random subset sums in finite abelian groups](https://arxiv.org/abs/2602.05768) studies coverage for a random subset. Coverage asks for at least one word at every site. The clocks here concern the empirical distribution of representation counts and equality of all counts. The following extensions isolate common usable menus for several exceptional factors and for two growing blocks. An open case is the full critical profile for three distinct growing blocks.

## Several long factors give a maximum of correlated normal variables

There is a further solution for arbitrary **fixed** exceptional factors. Let H be any fixed finite Abelian p-group of exponent Q>P, and let G=H × (Z/P)^d with P≥2 a fixed p-power and d→∞. Keep L=P^d, α,v,h,n₀,σ as in One longer factor. For each surjective linear form f from H to Z/Q, record the kernel of its reduction modulo D=Q/P. Keep just one f per distinct such kernel. Call the resulting finite set F. Then

    Pr(T≤floor(n₀+xσ/(αh))) → Pr(max_{f in F} Z_f ≤ x),

where the centered jointly normal variables have unit variances and correlations

    Corr(Z_f,Z_g)=(|image(f,g mod D)|^(1−p)−α²)/(α(1−α)).

Indeed every order-Q character has form f+(Q/P)β·y. For fixed f the active-menu argument above gives the same affine chart and a tight active threshold after centering at log L/h. Multiplying f by a unit only relabels β. All lifts sharing a reduced kernel have identical activation indicators, because these depend only on whether all menu differences belong to that kernel. There are only finitely many f including lifts, so their threshold errors vanish together on the Gaussian scale even when dependent. Joint activation requires the p−1 independent uniform differences in H to lie in the common kernel. This gives the displayed covariance and the multivariate central limit theorem gives the limit by simultaneous sign reversal. Lower orders have at most |H|L directions per order, so the same union estimate applies.

If H=(Z/(pP))^r, the distinct reduced directions are the (p^r−1)/(p−1) projective points, pairwise surjective modulo p. The limiting normal variables are independent and the CDF is Φ(x)^((p^r−1)/(p−1)). Thus adding a second 9-cycle to a growing ternary vector space changes the asymptotic probability at n₀ from 1/2 to **1/16**, with the same centering formula for the same number d of short factors. For D>p, two directions may agree at lower digits and the covariance formula retains their dependence.

## Two growing blocks and a change of mixing mechanism

For the adjacent exponents G=(Z/(pP))^r × (Z/P)^d let P=p^b≥2 be fixed, r≥1, and r+d→∞. For this section use

    C=(p^r−1)/(p−1),  D=d+r−1,  L=P^D,  α=p^(1−p),
    v=(p−1)!/P^(p−1),  w=1−v,  h=−log w,  A~Binomial(n,α),
    B_n=C E min(1,Lw^A).

The following **finite bounds** reduce an arbitrarily large walk to a scalar binomial tail. For n≥1 and T the exact mixing time,

    max(0, 1−B_n−b P L w^n) ≤ Pr(T≤n) ≤ min(1, 2(b+1)/B_n).

In particular B_n tending to infinity forces no mixing with high probability, and B_n tending to zero forces mixing with high probability. For the latter assertion B_n→0 forces n≥(1−o(1))log L/(αh) by concentration of A, making the lower-order correction vanish since α≤1/2.

**Chart structure.** There are C projective directions modulo p on the long factors. For each fix a unit pivot and change long coordinates so that direction becomes the first coordinate. Its normalized lifts are exactly the forms x₁+pβ·y with β in (Z/P)^D and y consisting of the other long coordinates reduced modulo P and all short ones. Thus every chart has a common active count A, different charts having their own counts. Conditional on its count, a chart has the affine active model above with L directions. Let Z be its surviving count and μ=Lw^A its conditional mean.

**Second moment.** Conditional on A, the ordered pairs with β differences having image size R=p^l have at most L R^D choices, 1≤l≤b. For R=P the projections are independent. Otherwise given that a first list is killed, the second is killed with probability at most v_R=(p−1)!/R^(p−1) by the shifted subgroup calculation. Hence given first survival the second survival probability is at most 1−v(1−v_R)/w ≤ w^(l/b), as established in the dependent-extension bound. Summing gives

    E[Z² | A] ≤ μ + sum_{l=1}^b μ^(1+l/b) ≤ (b+1)μ(1+μ).

Use the **weighted count** Y=Z/(1+μ). Its mean is E[μ/(1+μ)] between B_n/(2C) and B_n/C, and E Y²≤(b+1) E Y. The key point is that distinct charts have uncorrelated Y even though their whole survivor sets may interact. Expand each Z as a sum over directions. For any pair from distinct charts the two long coefficient rows are independent modulo p and so map onto the full pair of long coordinates. Their projected lists are independent, and each projected list determines both its own survival and its chart’s active count by reduction modulo p. The summands are therefore pairwise independent across charts. Chebyshev on the sum of Y gives the upper bound on perfect mixing. The lower bound follows from conditional Markov on each Z and a union bound over the ≤b P L lower directions killing at rate at least v.

### Two regimes in the leading time

Put c=lim log C/log L, g=−log(1−αv), q=αw/(1−αv), and let I(z)=z log(z/α)+(1−z)log((1−z)/(1−α)). For n~t log L, the exponential cost −log(B_n/C)/log L tends to

    J(t)=0                              for t≤1/(αh)
         t I(1/(th))                    for 1/(αh)≤t≤1/(qh)
         tg−1                           for t≥1/(qh).

Indeed each binomial mass at k has logarithm −n I(k/n)+O(log(n+1)) by factorial bounds, and there are n+1 terms. Minimize t I(z)+(thz−1)_+ on [0,1]. The unconstrained minimizers on the two pieces are α and q, leaving their common boundary when neither is feasible. Thus for c>0, T/log L converges in probability to the unique root J(t)=c, as J increases strictly after the zero segment. For c=0 the answer is 1/(αh), since below it even a single chart has μ exponentially large with high probability. In that case the sharper conditional second moment μ²+μ+sum_{l<b} μ^(1+l/b) gives survival with high probability.

The crossover is c*=g/(qh)−1. Below it the determining charts are unusually short of active trials, right at their individual threshold. Above it the time is (log L+log C)/g to leading order and a rare survivor within an active chart determines the threshold. This explains when a calculation using only the unweighted expected number of characters gives the wrong leading time.

### Exact finite thresholds and a large discrepancy

For p=P=3 the crossover lies between 0.122727236120947 and 0.122727236120948 by native_log at 128 trits. With k the largest integer satisfying L 7^k≥9^k, the clipped mean has the integer formula

    B_n = C [9^n sum_{i≤k} binom(n,i)8^(n−i)
               + L sum_{i>k} binom(n,i)7^i 72^(n−i)] / 81^n.

In the first sum the conditional mean exceeds or equals one, so the bound charges just the probability of this part. The second sum is an exponentially tilted binomial tail. A concrete consequence on (Z/9)^2 × (Z/3)^999 at n=40982 is

    B_n < 0.009981381664,     3L(7/9)^n < 10^(−100),
    E surviving primitive directions = 4·3^1000 (79/81)^40982
                                     > 554276276784642146329734532479163.

Thus more than 99% of menu schedules give perfect sampling while the mean number of surviving primitive directions is above 5.54×10^32. Rare schedules leave enough directions together to dominate that mean. The lower-order term bound follows already from (7/9)^10<1/10 and 3^1001<10^501.

The following brackets have probability at most 1% of being perfectly mixed at the early time and at least 99% at the late time. The last column gives the first step at which the expected surviving primitive count drops below one.

| r | d | early | late | mean below one |
|---|---|---|---|---|
|2|99|3322|4509|4450|
|10|91|4389|4973|4806|
|50|51|6323|6748|6564|
|2|999|37732|40982|43998|
|50|951|44986|45639|46112|
|500|501|65645|66070|65886|

Run `python3 -B bracket.py > bracket.log`, `python3 -B early.py > early.log`, and `python3 -B rare.py > rare.log`. The first script uses exact binomial recurrences and integer binary searches, reporting B_n and its first-sum share with 256-trit outward conversion in `bracket.json`. At r=2, C=4 makes B_n≥400 impossible, so the first search gives a zero placeholder at both sizes. The replacement in early.py uses the single-chart second moment for b=1, giving conditional probability of emptiness ≤1/(1+μ). If μ≥200 except on a tail of mass ≤1/200 the total probability of perfection is ≤1/201+1/200<1%. This yields the positive early times above. The third script checks the exceptional mean by integer division.

## Resolving the critical window for ternary blocks

For p=P=3 and c=lim log C/log L **strictly positive**, a sharper law holds. Define

    M_n=C E[1−exp(−Lw^A)],     A~Binomial(n,1/9),    w=7/9.

Then Pr(T≤n)−exp(−M_n)→0 along any sequence of times. Thus the correct replacement for counting individual characters is to calculate a Poisson occupancy probability inside a random chart, then a Poisson zero probability across charts. The nested expression retains the discrete active count, including at the crossover.

Here are details to handle the dependence between charts.

**Localization.** Write f(a)=min(1,Lw^a), g(a)=1−exp(−Lw^a). They satisfy (1−1/e)f≤g≤f. Cases M_n→0 or infinity follow from the finite bounds. Pass to a subsequence with M_n tending to a finite positive limit m₀. Then B_n is bounded above and away from zero. Monotonicity and the rate function give n/log L→t with J(t)=c>0. Under the probability measure on active counts proportional to Pr(A=a)f(a), a/n concentrates exponentially around

    x*=max(q,1/(th)) < α.

This is the unique minimizing point of the rate calculation, with positive gap outside any fixed neighborhood. Here q=7/79, α=1/9 and x*>0.

**Exposing an independent tuple.** Fix k distinct charts independent over F₃ in the long coordinates. Transform the long coordinates by an invertible matrix modulo nine so that the first k low directions are coordinate projections. Subtract the first menu entry everywhere. At each time the two remaining translations give for each of the k coordinates a low pair U_i in F₃², independently uniform across i and time. A_i counts times U_i=0. Call the remaining D−k+1 low pairs per menu V, including all short coordinates. All these V are independent uniform. High trits of the first k coordinates are also independent uniform pairs.

For chart i a lift survives iff at each of its active times its projected high pair avoids the forbidden set F={(1,2),(2,1)}. The projected pair is its independent high pair plus a linear combination of the other k−1 low pairs and V. Indeed the pivot coefficient is one and other long coefficients are multiples of three. Conditional on all low data U,V, the k chart events are independent. Their success probabilities (success here means at least one survivor) are at most f(A_i) by counting lifts.

Under the product of the tilted count laws above, each U_i sequence given A_i is uniform with exactly that many zeros and independent uniform nonzeros elsewhere. In particular every joint low pattern occurs a positive proportion of times except on an exponentially small event. More precisely for counts in a small fixed neighborhood of x*, empirical pattern frequencies concentrate exponentially near the product probabilities formed with zero masses A_i/n and other masses (1−A_i/n)/8. Generate independent rows with these probabilities and condition on the k counts being their means. The conditioning probability is at least (n+1)^(−k) by binomial modes, so exponential concentration of the finitely many pattern frequencies persists.

**One chart given the other low sequences.** Fix any such good U. With probability taken over V, its conditional success probability differs from g(A_i) in mean absolute value by o(f(A_i)), uniformly as n grows. To see this, take either one or two independent replicas of the chart’s high sequence sharing V. Count surviving lifts in each replica. A lift carries a row consisting of its replica unit vector and its coefficients on V, plus a fixed shift from the other low pairs. For a fixed factorial moment order l, independent rows give independent uniform outputs at each active time. Their count is asymptotic to L^l, because there are L/3^(k−1) choices of free coefficients and l is fixed.

Tuples of rank j<l number O_{k,l}(L^j). Conditional on the j basis rows avoiding F at all active times their outputs are independent uniform on the seven allowed pairs. Any additional row involving at least two nonzero coefficients then hits F with probability bounded below at each time, regardless of shift. Indeed two translated seven-element subsets of a nine-element group intersect, so the sum of two scaled allowed sets covers the group. For a single coefficient the replica columns force coefficient one and the same replica. Distinct lifts then have differing shifts on a positive fraction of active times by the pattern property. F has no nonzero translation symmetry, so the extra row again has a fixed chance to hit F at each of those times. Thus the contribution is at most O_{k,l}((Lw^(A_i))^j exp(−δn)) for some δ>0.

When μ=Lw^(A_i) tends to a positive finite value, joint factorial moments therefore give independent Poisson limits for the two replicas, so the conditional probability concentrates by its first two moments. When μ→0, the second factorial moment is at most μ²+O(μ exp(−δn)), giving relative error o(1) by the first two inclusion-exclusion bounds and the conditional upper bound μ. When μ→∞ the same bound gives probability of emptiness o(1). Subsequence selection gives the asserted uniform estimate.

Let I_k count ordered independent successful tuples. Telescoping the product of the conditional probabilities, bounding each other factor by f, gives E I_k→m₀^k. Indeed the k low sequences are independent, and the negligible errors above are measured relative to (E f(A))^k. There are asymptotically C^k independent tuples.

**Dependent extensions.** A distinct chart in the span has a low pair that is a linear combination of j≥2 of these k pairs. Under the product pattern law at x* its active fraction is

    α+(1−α)((x*−α)/(1−α))^j > x*.

This follows by multiplying the common nontrivial Fourier coefficient of the zero-biased uniform distribution on F₃², or by expanding it as uniform plus a signed multiple of point mass minus uniform. The strict inequality follows since the ratio is in (−1,0). Moreover a positive fraction of times have the combination zero but at least one contributing pair nonzero. Both facts hold with fixed margins for all nearby good patterns. Thus the extra chart has at least n(x*+η) active times for some η>0, and at least ηn of these admit a nonzero contributing low pair.

Condition on U and prescribe one surviving lift in each basis chart. These k survival constraints have probability product_i w^(A_i), independent of V. Given them, the selected projected high pairs are independent over charts and time, uniform on the allowed seven pairs when active and unrestricted otherwise. They remain independent of V. The extra chart’s high projection is their same linear combination plus a known carry depending on U and a linear combination of V. This follows by lifting the combination of the first k normalized long coordinates modulo nine and adding arbitrary multiples of three in the long coordinates and arbitrary short coefficients. For normalized extra lifts with nonzero residual coefficient on V, the extra output is uniform at each active time after integrating V. There are at most L such lifts. Those with zero residual coefficient number at most 3^k since the coefficients on V are then fixed. At the ηn times with some nonzero contributing low pair, one contributing high pair is unrestricted, so these exceptional lifts also have an exponential survival bound. A union bound for the extra chart is therefore

    L w^(n(x*+η)) + 3^k w^(ηn) ≤ exp(−δ' n)

for some δ'>0, since x*≥1/(th).

Summing over the selected lifts multiplies this bound by product_i μ_i. In the localized neighborhood μ_i/f(A_i)≤exp(h ε n+o(n)) if each frequency lies within ε of x*. Choose ε sufficiently small after fixing the strict margins. This still gives o(product_i f(A_i)). Outside good patterns the original independent-chart bound product_i f(A_i) suffices by tilted concentration. There are only boundedly many dependent extensions per independent tuple. Consequently their expected count tends to zero. Applying the truncation argument with I_k from the equal-factor case gives Poisson(m₀) for the count of successful charts. The lower orders vanish as before. This completes the nested law.

**Calibration.** To use the formula numerically the first Poisson argument is a conditional approximation in the limit. For finite guaranteed bounds use B_n or the exact mask enumeration instead. The result concerns independent uniform menus and fixed p=P=3, with log C/log L tending to a positive constant.

### Reading the critical law as a time correction

Let N=log L, a₀=N/h and R_n=C L exp(−gn). The exact change of binomial measure gives

    M_n/R_n = E_q ψ(exp(N−hA)),   ψ(z)=(1−exp(−z))/z,

where under E_q the count is binomial(n,q). Above the crossover c>c*, at n=(log C+N)/g+O(1) this ratio tends to 1 since qn−a₀ grows linearly. In the crossover layer, if

    (qn−a₀)/sqrt(nq(1−q)) → z

then the ratio tends to Φ(z), by bounding ψ between 0 and 1 and using the binomial CLT on either side of the step at a₀. In particular for log C=(crossover value)·N+o(sqrt(N)) and n=(log C+N)/g+O(1), the effective mean is **half** the raw mean asymptotically. The displacement of a fixed probability level is −log(2)/g steps before integer rounding.

Below the crossover, 0<c<c*, take n/N→t with J(t)=c. Set x=a₀/n, θ=a₀−floor(a₀), and ρ=α(1−x)/(x(1−α)). Then

    M_n ~ C exp(−n I(x)) / sqrt(2π n x(1−x)) × H(θ,ρ),
    H(θ,ρ)=sum_{j in Z} ρ^(j−θ) [1−exp(−exp(h(θ−j)))].

Indeed x stays inside (q,α), so 1<ρ<1/w away from endpoints. At a fixed offset j from floor(a₀) Stirling’s formula gives the displayed mass factor and ρ^(j−θ). The exact adjacent mass ratios decrease with the count. On the left this gives a geometric majorant with factor strictly below one, and on the right the extra w^j from clipping converts the increasing mass bound to a geometric majorant too. Truncating both tails gives uniform relative equivalence. The sum is positive, bounded and periodic in θ by reindexing. This tracks the fractional part of the active threshold.

In particular, let n* be the real solution of n* I(a₀/n*)=log C on the branch q<a₀/n*<α. A bounded, nondegenerate mixing window occurs at

    n = n* − log(n*) / (2 log((1−a₀/n*)/(1−α))) + O(1).

Differentiate n I(a₀/n) to obtain the denominator’s logarithm. The second derivative is O(1/n) here, so the Taylor error over O(log n) steps vanishes. Integer times matter in all three regimes.

## A periodic effect hidden eighteen decimal places down

At the ternary crossover put s=√(nq(1−q)), Δ=nq−a₀ and θ=a₀−floor(a₀). Suppose Δ stays bounded and R_n stays bounded above and away from zero. Then the **actual** perfect-mixing probability satisfies

    Pr(T≤n) = exp{−R_n [1/2 + (Δ − (1−2q)/6 + F(θ))/(s√(2π))]} + o(1/s),

where the continuous periodic coefficient is

    F(θ)=θ−1/2 + sum_{j in Z} [ψ(exp(h(θ−j)))−1_{j≥1}].

The leading half and the discrete shift Δ are much easier to see than the dependence inside F. At two phases, rigorous enclosures give

    2.653923341625 × 10^(−18) ≤ F(0)−F(1/2) ≤ 2.653923341626 × 10^(−18).

The interval certifies the coefficient itself. The remainder estimate is asymptotic. The phases are meaningful even though D is integral. Indeed a₀=D log(3)/log(9/7) has irrational slope by unique prime factorization, so the fractional parts are dense. Taking r nearest to the crossover times D plus log(2)/log(3) and n nearest to a₀/q keeps R_n and Δ in the specified regime.

### Deriving the coefficient

First expand M_n/R_n under the tilted binomial law. Replacing ψ by the step 1_{A>floor(a₀)} gives

    1/2 + [Δ+θ−1/2−(1−2q)/6]/(s√(2π)) + o(1/s).

For detail, writing z=(A−nq)/s, Stirling expansion of the binomial mass is φ(z)/s times 1+(1−2q)(z³−3z)/(6s)+O((1+|z|^6)/s²), where φ is the standard normal density. This follows by expanding the entropy through cubic order and its square-root prefactor through linear order for |z|≤log n. The excluded tails are o(1/s) by the binomial exponential bound. Midpoint integration over intervals of width 1/s contributes a total error O(1/s²) by integrability of the second derivatives. The lower edge for the step is (floor(a₀)+1/2−nq)/s and the integral of (z³−3z)φ(z) over z≥0 is −φ(0). This gives the stated expression. The smoothed-minus-step terms decay geometrically on both sides. Multiply their sum by s and apply the local estimate at each fixed offset, using the uniform bound on s times any binomial mass for the tails. This yields F. Reindexing at θ+1 shows periodicity.

### Why the expansion transfers from M_n to perfect mixing

We strengthen the preceding nested law here to error o(1/s). This extra argument is needed because convergence alone would not identify a first correction. Write K=ceil(log n) using natural logs. In the independent tuple calculation for 1≤k≤K, use weight product_i μ_i instead of product_i f(A_i). Its expectation is (R_n/C)^k. Under this tilt **all** pairs U_i at all times are independent with zero probability q and other values equally likely. The remaining pairs V keep their uniform law. Write P_i for conditional chart success given U,V. Both P_i/μ_i and g(A_i)/μ_i are in [0,1]. Uniformly for k≤K,

    E_tilt |P_i−g(A_i)|/μ_i = o(1/s).

Here and below the division is inside expectation. To verify this, index the possible counts by j=A_i−floor(a₀). Each has probability O(1/s). For j≤0 use 1/μ_i≤exp(hj). For j>0 use the second factorial moment of surviving lifts. Pairs differing on free columns contribute at most μ_i². For pairs differing only among the other k−1 low coordinates there are at most L 3^k choices. Conditional on A_i, the other low pairs are still independent across times. Every nonzero combination has a uniformly positive probability of a nonzero shift, since a nontrivial convolution has maximal point mass no larger than the largest input mass. Such a shift eliminates at least one of seven allowed outputs. Thus the additional term is at most μ_i 3^k exp(−δ A_i) for an absolute δ>0. The relative error for j>0 is bounded by O(exp(−hj))+O(3^K exp(−δ floor(a₀))). The geometric majorants reduce the required estimate to convergence for each fixed j.

At each fixed j the earlier two-replica argument applies uniformly for k≤K. More explicitly, conditional on A_i, the O(3^K) nonzero combinations of the other low rows each shift a positive fraction of the active times except with probability O(3^K exp(−δ' A_i)) by the binomial tail bound. For a fixed moment order l the rank-j' tuple bound gains at most a factor 3^(Kl) from the shifts, polynomial in n and dominated by exponential suppression. The fraction of full-rank tuples tends to one uniformly since the free dimension is D−k+1. Thus conditional success concentrates as before for μ_i in a compact positive interval. Together these estimates give the claimed o(1/s) by truncation in j.

It follows by telescoping that |E I_k−M_n^k|≤R_n^k [k o(1/s)+O(3^K/C)] uniformly through K, since the fraction of dependent tuples is O(3^K/C). For dependent extensions, the same μ tilt makes the zero probability of any dependent combination at least α−(α−q)^2/(1−α)>q. The probability of a zero combination with some contributing nonzero pair is at least this bound minus q². Across times these trials are independent. Thus the good margins used above hold except with exponentially small probability uniformly in k. On good patterns the same residual-lift bound applies since a₀=nq+O(1). Consequently the expected number B'_k of ordered successful independent k-tuples with one distinct dependent extension is at most R_n^k 3^K exp(−δ''n) for a positive constant δ'' after reducing that constant if needed.

Finally let Z count successful charts and put I_0=1. Multiply the truncated alternating sum through K−1 of (−1)^j I_j/j! by Z. The identity ZI_j=jI_j+I_(j+1)+B'_j (B'_0=0) cancels all internal terms. For Z>0 a nonzero I_K implies Z≥K, so after division the absolute error from approximating 1_{Z=0} is at most I_K/K! + sum_{j<K} B'_j/j!. For Z=0 the approximation is exact. Taking expectations gives o(1/s) because R_n is bounded and K! dominates any fixed exponential in K times any fixed power of n. The exponential series tail and the contribution of lower orders are also o(1/s). This establishes the transfer.

### A stronger transfer estimate at the crossover

The preceding transfer can be sharpened to an error O(exp(−c₁ n^(1/3))) for some c₁>0 in approximating Pr(T≤n) by exp(−M_n) under the bounded Δ and bounded positive R_n assumptions. This separates the arithmetic of the scalar binomial smoothing from residual chart dependence at every fixed algebraic order. The estimate applies to the unexpanded M_n.

Take K=floor(n^(1/3)) instead. The dependent extension and alternating-sum bounds remain valid since the factors 3^K are subexponential and the tilted combination estimates are uniform. For the independent-chart approximation condition on A_i. When μ_i<exp(−K), the relative second-moment estimate already gives exponentially small error in K since A_i is at least a fixed multiple of n. For μ_i>K append independent active constraints until wK<μ_i'≤K. This makes the empty event more likely, so it suffices to bound emptiness in the extended case. Generate all additional low shifts and free columns independently with the same tilted other-row law, and use independent uniform projected high input pairs.

In the remaining range exp(−K)≤μ≤K (including extended cases), the active length is a₀+O(K+log K), of order n. Outside probability exp(−Ω(n)) every nonzero low shift combination differs from zero on a fixed positive fraction of active rows by the same union bound. For one or two replicas together consider the factorial moments of their **total** survivor count through order 32K+1. For replica number u=1 or 2 and order l in this range they equal (uμ)^l up to absolute exp(−Ω(n)) error uniformly on good shifts. Indeed among ordered choices with replacement the dependent fraction is at most l·3^l / 3^(D−k+1) by sequential exposure of the free coefficients. The full-rank contribution thus has the stated accuracy. For rank j<l, choices of basis positions, dependent coefficients and remaining shifts together give at most

    2^l (uL)^j (u·3^(j+k))^(l−j)

tuples. After the j survival factors the cost of all prefactors is exp(O(K²+K log K)). The first dependent row still costs exp(−Ω(n)) uniformly in l. For at least two nonzero coefficients, freeze all other allowed pairs before applying the two-set intersection bound. For one coefficient use the good shifts. This justifies the moment bound even for growing l.

Bonferroni bounds for emptiness truncated at 32K and 32K+1 therefore differ from exp(−uμ) by at most exp(−20K) for large n, using (2e/32)^(32K) for the Taylor tail. Averaging over the exceptional shift event preserves this bound up to a constant. The one- and two-replica estimates bound the mean square deviation of conditional emptiness from exp(−μ) by O(exp(−20K)). Taking square roots and dividing by μ≥exp(−K) still leaves exponential accuracy in K. For the extended case the one-replica estimate bounds the original emptiness by exp(−wK)+O(exp(−20K)) in expectation. This proves the stronger relative estimate needed in the same telescoping argument.

### Reproducible arithmetic for the crossover

Use the following commands in order. Each imports the same peer-local engine through explore.py.

    python3 -B crossover.py > crossover.log
    python3 -B ripple.py > ripple.log
    python3 -B correction.py > correction.log

The files crossover.json, ripple.json and correction.json retain receipts. crossover.py centers the binomial(n,7/79) weights at the mode with unit weight, propagates adjacent ratios in 112-trit balls, then divides by the accumulated weight. Each omitted tail is bounded by the next term over one minus the next ratio, since the outward ratios decrease. The cutoff is 3^(−30) per tail for both sums. For log μ≥45, ψ≤exp(−45), and for log μ≤−45 the difference from one is at most exp(−45). For log μ≥5 the discarded exp(−μ) in the numerator is smaller than 3^(−30). Each is enclosed explicitly. Native logarithms determine both rounded indices by agreeing endpoint roundings.

| D | n | enclosed M_n/R_n, truncated | first correction error (exact ratio minus prediction), approximate |
|---|---|---|---|
|100|4934|.530652029991|−.001096|
|1000|49335|.509670287815|−.00003540|
|10000|493351|.503073415727|−.000001131|
|100000|4933511|.500989114749|−.00000003671|
|1000000|49335108|.500313091934|−.000000001163|
|10000000|493351078|.500099944527|−.0000000000373|

For the last row M_n/R_n lies in [0.5000999445276,0.5000999445277] and exp(−M_n) in [0.6069435742573,0.6069435742574]. These enclose expressions, with the probability transfer given asymptotically above. The residual after multiplication by s³ stays between −9.39 and −8.71 in the six examples, motivating the next correction.

ripple.py sums j from −N through N. The positive and negative omitted tails have opposite signs and each is bounded by (7/9)^N/(1−7/9), from 1−ψ(z)≤z and ψ(z)≤1/z. For log μ>6 it bounds exp(−μ) by 3^(−100). At (scale,N)=(180,270) and (256,400), phase zero and one enclosures overlap and the zero-minus-half difference excludes zero. The tighter pair gives the interval reported above. correction.py uses N=150 with the same two-tail inequality and the 112-trit ψ implementation. Its comparison input is the outward decimal interval in crossover.json.

### The next term and the missing even powers

The observed s³ rescaling has a structural explanation. With bounded Δ, M_n/R_n has an asymptotic expansion starting at 1/2 followed by **only odd inverse powers of s**, with coefficients depending on θ and Δ. A convenient formula uses a random integer J independent of the tilted binomial with

    Pr(J≤j)=ψ(exp(h(θ−j))),   m=J−1/2−θ−Δ.

This is a CDF with geometric tails by the previous bounds. Consequently M_n/R_n=Pr(A≥floor(a₀)+J). Put u=q(1−q), a=(1−2q)/6, b=(1−6u)/24, c=a²/2, d=(1−2q)(1−12u)/120, e=ab, f=a³/6. Here a through f are local polynomial coefficients. Then

    M_n/R_n = 1/2 + E[−m−a]/(s√(2π)) + E[P(m)]/(s³√(2π)) + O(s^(−5)),
    P(m) = m³/6 + 3am²/2 + (−3b+15c)m + 3d−15e+105f − (m+3a)/24.

Summing the integer tails gives E[−m]=Δ+F(θ).

**Derivation.** In the local binomial expansion in standardized coordinate z, write H_j φ=(−1)^j φ^(j) for the probabilists’ Hermite polynomials. The mass divided by grid spacing 1/s is φ times

    1 + a H₃/s + (b H₄+c H₆)/s² + (d H₅+e H₇+f H₉)/s³ + …

To check the coefficients expand n log(1−q+q exp(it/s))−itnq/s. The first terms after −t²/2 are a(it)³/s, b(it)^4/s² and d(it)^5/s³. Exponentiation gives the displayed coefficients and Gaussian Fourier inversion gives H_j. This expansion works to any fixed order. Indeed on |t|≤log s the logarithm is analytic near zero with Taylor remainder at the next order bounded by that inverse power of s times a fixed polynomial in |t|. Exponentiation retains a Gaussian integrable envelope. Up to the inversion endpoints ±πs, the remaining characteristic function is bounded in modulus by exp(−2s² sin²(t/(2s)))≤exp(−2t²/π²). One can expand two orders further before summing over |z|≤log s to absorb any logarithmic factor in the uniform inversion remainder. Binomial and J tails outside |z|≤log s and |J|≤(log s)² are smaller than any fixed inverse power.

Sum on the midpoint lattice beginning at boundary m/s. Midpoint Euler–Maclaurin for a density B gives its upper integral plus B′(m/s)/(24s²), followed by odd derivatives times even inverse powers. For these Gaussian polynomials the remainder after any prescribed order is bounded by the next required order by retaining extra terms and using integrability of derivatives. The integral of H_j φ from z upwards is H_(j−1)(z)φ(z) for j≥1. Expand at zero using the finite moments of m. The first derivative term contributes −(m+3a)/24 to the cubic polynomial. At order s^(−l) the density correction has parity l, and every nonconstant Hermite term integrates to the opposite parity. Every odd derivative also flips parity. The zeroth normal tail has constant 1/2 plus odd powers. Thus after substitution only odd total powers survive, to every fixed order.

**Check.** Run `python3 -B cubic.py > cubic.log` after the earlier scripts. See cubic.json. For |Δ|≤1 the two omitted tails |j|>240 have individual masses at most (7/9)^(|j|−1) and |P(m)|≤10(|j|+3)^3 there. The majorant ratio is below 4/5, so the combined bound 100·244³·(7/9)^240 is below 10^(−12), included before division by √(2π). At D=100000, the cubic coefficient lies in [−9.2308330905,−9.2308323415] and the remaining discrepancy lies in [3.042,3.156]×10^(−12). The two largest D comparisons include zero at the retained decimal precision, limiting what those samples resolve. The expansion concerns the effective ratio. With the stronger transfer estimate one may insert the expansion in the exponential for the actual CDF. Expanding that outer exponential itself generally introduces even powers.

### Independent Fourier check and the size of the full oscillation

There is also a closed expression for every harmonic. Take U uniform on (0,1) and E independent exponential of mean one. Then V=log(U/E)/h has CDF ψ(exp(−hx)), by integrating exp(−U exp(−hx)). Thus J=ceil(θ+V) almost surely and

    F(θ)=−E[V] + E[{θ+V}−1/2].

The mean is (1−γ)/h, using the Euler constant γ=−Γ′(1), since the expectations of log U and log E are −1 and −γ respectively. For integer k>0 put τ=2π/h. Integrating the sawtooth against each Fourier mode and taking expectation gives coefficient

    −Γ(1−ikτ) / ((1+ikτ) 2πik).

The paired harmonic amplitude is consequently

    A_k = sqrt(π kτ / (sinh(π kτ)(1+(kτ)²))) / (π k).

This uses the [gamma modulus identity, DLMF 5.4.3](https://dlmf.nist.gov/5.4.E3) and Γ(1+z)=zΓ(z). The ratio A_(k+1)/A_k is below ρ=exp(−πτ/2) since the hyperbolic sine grows by more than exp(πτ) and the remaining prefactor decreases. Absolute convergence justifies evaluation at every phase. The full range lies within 2 A₂/(1−ρ) of 2 A₁ by evaluating at opposite first-harmonic extrema and bounding the uniform remainder.

Run `python3 -B harmonic.py > harmonic.log` after ripple.py. The independent 256-trit amplitude is between 1.40289824738575636756 and 1.40289824738575636757 times 10^(−18). The vector of opposite-phase differences at 0 and 1/4, divided by two, recovers that amplitude up to at most 2 A₃/(1−ρ) before rounding, since even harmonics drop out. Its interval agrees. The **entire range** of F is between 2.80579649477151272639 and 2.80579649477151274387 times 10^(−18). As a separate check the mean of the four phase samples has harmonic error ≤A₄/(1−ρ), yielding γ in [0.57721566490153286060651209008240243104215931,0.57721566490153286060651209008240243104215937]. See harmonic.json for endpoints and scale. The smallness of the ripple is explained by the exponential attenuation of the first harmonic, and the second is smaller by another factor below 9×10^(−18).

## Binary blocks need a different inner probability

On G=(Z/4)^r × F₂^d with D=d+r−1, L=2^D, C=2^r−1, and log C/log L→c>0, set A~Binomial(n,1/2). Define g_D(a) as the probability a uniform binary a×D matrix maps some vector to an independent uniform binary right-hand side. Equivalently it is E[2^(rank−a)]. Then

    Pr(T≤n) = exp(−C E g_D(A)) + o(1).

The rank formula is computable with the R recurrence in Exact finite algorithm. This corrects the inner Poisson approximation, which here gives a strictly different critical profile below the crossover.

### Private rows give independence in the limit

Now v=w=α=1/2 and q=1/3. A single chart on a active rows asks whether a uniform binary affine system is consistent, since avoiding a kill requires high bit zero. The mean number of solutions is μ=L2^(−a) and the second moment ≤μ+μ² by pairwise independence. Thus f(a)/2≤g_D(a)≤f(a), f(a)=min(1,μ). The same rate localization applies with g_D in place of g. At a finite positive limiting chart mean, for fixed independent k charts, tilt their low sequences by product f(A_i) as before. Counts concentrate at x*=max(q,1/(th))<1/2 and every fixed joint binary pattern occurs a positive fraction of times with exponentially high probability.

Given the k low sequences, each chart’s active matrix consists of the other k−1 low columns restricted to its active rows, plus D−k+1 fresh uniform columns shared with the other charts. Fixed columns have full rank k−1 by the pattern property. Choose k−1 pivot rows for each based only on these fixed columns. Expose all pivot rows of the fresh columns, and every row active in two or more charts. Each chart still has linearly many unexposed **private** rows where only it is active. Eliminate fixed columns with the chosen pivots. For a given chart the nonpivot fresh rows after elimination are marginally independent uniform rows, conditional on its own pivot entries. Whenever the exposed nonpivot row count lies a fixed positive fraction of n below D−k+1, these rows have full row rank except with exponentially small probability. This exposure estimate is used for counts within a small linear margin above D or below it. For larger counts use the full-column estimate below.

When a_i≤D+o(n), after this exposure the unexposed rows are independent across charts and remain uniform even after the pivot subtractions. By invariance under column changes the final rank law depends on the exposed rows only through their rank. Given all exposed blocks of full row rank, the law for each is therefore the same up to exponentially small error as for a fresh (a_i−k+1)×(D−k+1) matrix plus the pivots. A fresh a_i×D matrix has the same reduced law upon conditioning on its first k−1 columns being independent, an event with exponentially small complement. For localizing counts it suffices to take a_i≤D+εn for ε smaller than half the private fraction. In this case relative error after division by f remains negligible by taking ε smaller still than the exponential rate divided by log 2. Alternatively the following full-column argument handles all a_i>D+εn. After eliminating the fixed columns, a uniform matrix then has full column rank except with probability ≤2^(D−a_i). The normalized conditional consistency probability 2^(rank−a_i)/f(a_i) is one on full rank and at most one always. This gives the same product estimate for all counts by replacing these large-count factors first. The independent high bits are independent right-hand sides. We obtain E I_k~(C E g_D(A))^k.

For a distinct dependent direction the binary analogue of the active fraction is 1/2+(1−2x*)^j/2 for a combination of j≥2 rows, since activity is even parity. It exceeds x*, and there is positive probability of an active combination with some input inactive. Under prescribed basis solutions the high bit is fixed on active rows and unrestricted on inactive rows. The common residual-column argument above therefore bounds the extra solutions by L·2^(−n(x*+η))+2^k·2^(−ηn) before the same localization adjustment. This yields vanishing expected dependent extensions and the same truncated Poisson argument. Lower orders disappear by the finite bounds.

### Why the distinction persists

Take a=D+j for fixed integer j and write μ=2^(−j). The limit g∞(j) exists. Conditioning on the first equation gives

    g_D(a)=(1−2^(−D))g_(D−1)(a−1)+2^(−D−1)g_D(a−1).

The change along each diagonal is summable. Transposing gives g_D(a)=μ g_a(D). For μ≥1, inconsistency occurs when a nonzero left vector kills the matrix and maps the right-hand side to one. These events are pairwise independent for distinct nonzero vectors. The first two union terms imply limiting inconsistency at least 1/(2μ)−1/(8μ²)>exp(−μ), since the inequality holds at one and the ratio to exp(−μ) increases. For μ≤1 transposition gives g∞(j)≤μ−μ²/2+μ³/8<1−exp(−μ), by the alternating series through degree four. Thus the Poisson substitution overestimates every limiting diagonal mark.

For 0<c<c* the subcritical lattice formula applies with θ=0 and H replaced by sum_j ρ^j g∞(j) by the same geometric majorants. This constant is strictly smaller than the one using Poisson marks. At a nondegenerate transition the resulting two predicted CDFs consequently stay separated.

### A partial theta series and an exact product

The binary limiting mark admits a closed series. Write Q₀=1/2 here, and (x;Q₀)_∞=product_{m≥0}(1−x Q₀^m). Then

    g∞(j)=sum_{m≥0} (−1)^m 2^(jm−m(m+1)/2),
    H_bin(ρ)=sum_{j in Z} ρ^j g∞(j)
            =(Q₀;Q₀)_∞² / [(1/ρ;Q₀)_∞ (Q₀ρ;Q₀)_∞],    1<ρ<2.

The mark is best evaluated at j≤0 and reflected by g∞(j)=2^(−j)g∞(−j) for positive j, avoiding large alternating terms.

To derive it let K denote the left nullity of a uniform a×D binary matrix, so g_D(a)=E 2^(−K). Denote by [K,m] the number of m-dimensional subspaces of a K-dimensional binary space. The identity

    z^K = sum_m [K,m] product_{i=0}^{m−1}(z−2^i)

follows by taking z=2^l and grouping maps from the K-space to the l-space by kernel, then by polynomial equality. The expected number of m-subspaces of the left kernel is [a,m]2^(−Dm). Insert z=1/2 and [a,m]=product_{i<m}(2^a−2^i)/(2^m−2^i) from counting ordered bases. At a=D+j this gives the exact finite series with the displayed limiting summand multiplied by product_{i<m}(1−2^(i−a)), which vanishes for m>a. Dominated convergence at fixed j gives the partial theta series.

Split H_bin at zero and reflect the positive j. The two geometric sums give, with x=1/ρ and q₀=Q₀,

    S(x)=sum_{m in Z} (−1)^m q₀^(m(m+1)/2)/(1−x q₀^m).

Indeed the negative indices m=−l−1 give the positive-j contribution with ratio ρ q₀^(l+1). All interchanges after reflection converge absolutely. Shifting the bilateral series gives S(q₀x)=−x S(x), since the extra sum of (−1)^m q₀^(m(m−1)/2) cancels under m↔1−m. The claimed product has the same functional equation and simple poles at all integral powers of q₀, with no zeros in the punctured plane. The ratio has removable singularities there and is bounded by its maximum on a compact fundamental annulus under scaling. Hence it is constant by removable continuation at zero and Liouville’s theorem, and multiplication by 1−x at x=1 fixes the constant to one. This is a direct derivation of the classical bilateral partial-fraction identity in the normalization needed here.

The symmetry ρ↔2/ρ and strict convexity in log ρ from the positive series give a unique minimum at √2. Run `python3 -B theta.py > theta.log`. The independent 192-trit evaluations at √2 by the bilateral sum and samcalc balanced_product both give

    4.942573781886358755896634438906585328595597
      ≤ min H_bin ≤
    4.942573781886358755896634438906585328595598.

The square mark is within [0.610321518048266425924048782090628564983520,0.610321518048266425924048782090628564983521]. Both 4/3 and 3/2 give H_bin beginning 5.11121995384179. In theta.json the first 20 terms of each nonpositive mark use alternating remainder ≤2^(−210). The positive product after 160 terms uses 1 minus the omitted sum as lower tail bound and one as upper. The reflected bilateral sum through 320 uses the two geometric tails bounded by 2ρ^(−321)/(1−1/ρ) at the minimum.

### Finite checks and a faster way to calculate the binary mark

The direct rank computation in `python3 -B affine.py > affine.log` chooses r=max(2,floor(D/10)), d=D+1−r and the first n with C E g_D(A)≤1. Its precursor affine_first.py chose r=1 at D=10. Then C=1, so the expected count never exceeds one and the proposed search bracket failed (affine_first.log). The corrected cases use at least two long factors for the crossing experiment. This is a search parameter choice. The rank law also covers a single long factor.

Large denominators made repeated Fraction reductions in the direct rank recursion slow. For faster evaluation define T(D,a)=2^((D+1)a)g_D(a), a count including the right-hand side. The first-equation recurrence gives

    T(0,a)=T(D,0)=1,
    T(D,a)=T(D,a−1)+2^a (2^D−1) T(D−1,a−1).

Keep a single row of counts, overwriting from small to large a while carrying the previous diagonal value. To average with Binomial(n,1/2), use Horner evaluation of the binomial-weighted row at 2^(D+1) from a=0 upward, then divide once by 2^((D+2)n). This avoids repeated rational simplification and yields the same exact mark. The script `python3 -B fast_affine.py > fast_affine.log` uses this method. See affine.json and fast_affine.json for 128-trit expression bounds. At D=160, r=16, n=408 the nested rank expression lies in [0.408180278664,0.408180278665] versus [0.397166054138,0.397166054139] with Poisson marks. For all six dimensions 10, 20, 40, 80, 160 and 320 the two implementations give the same bracket index and the same reported 12-place rank-expression endpoints. At D=320 the first index is 822, the expression lies in [0.386914622775,0.386914622776] and the Poisson proxy in [0.376655536870,0.376655536871]. At D=640,r=64, n=1652 the nested rank expression lies in [0.405401412068,0.405401412069]. The intervals enclose the approximating expressions. Their transfer to true probabilities is asymptotic.

## Arbitrary finite Abelian p-groups via successive conditioning

The multi-block question has a general solution for finite probability bounds and the leading time at fixed exponent. The fine critical profile beyond two growing blocks remains open.

Write R_i for the number of cyclic factors of order at least p^i, i=1,…,b, with b the exponent index. The group order is p^(sum R_i). Set α=p^(1−p), w=1−(p−1)!α. For characters of order p^j build a tree of depth j, with branching counts

    B₁=(p^R_j−1)/(p−1),   B_i=p^(R_(j−i+1)−1)  for 2≤i≤j.

Each leaf represents one surjection to Z/p^j up to a unit. At depth i retain the kernel after reducing that surjection modulo p^i. To count branches, normalize a unit pivot on a factor of order at least p^j to coefficient one, using the first unit index to choose it consistently. The initial projective choice uses the R_j longest eligible factors. At digit i each factor of order at least p^(j−i+1) can contribute a new digit except the pivot, and shorter factors must still have zero there. The tree has no duplicated directions since two surjections with the same kernel differ by a unit.

Each normalized menu has p−1 independent uniform differences. A row is active at a node if all differences are in its kernel. Given the active row set, the corresponding differences are independent uniform on the kernel. A child keeps an active row with probability α. At the final digit, a leaf survives a row unless its entries cover every residue after division by p^(j−1). Its conditional survival probability per active parent row is w.

**Pair property.** For any two leaves branching into distinct children of a node at depth i−1, restrict both forms to the parent kernel and divide by p^(i−1). These map onto Z/p^(j−i+1) and have distinct kernels modulo p. The pair is surjective modulo p and hence onto the full pair, since two image vectors with unit determinant generate it. Conditional on the parent active rows, the two projected lists are therefore independent. This is a statement for any two leaves across children. Whole subtrees need not be independent.

### Two scalar recursions

For n active input rows start a leaf with score one if surviving and zero otherwise, of mean w^n. Work upward. For i from j down to one, let m(n) be the mean of one child score and combine B_i children. Before passing to the next level replace a function f(n) by E[f(Binomial(n,α))]. There is no such replacement after the root combination.

* **Upper bound U_j.** Start m(n)=w^n and combine by f(n)=min(1,B_i m(n)). The union bound and conditioning give an upper bound on any surviving leaf of this order. Retain the unclipped root value V_j=B₁m(n).
* **Lower bound L_j.** Start the same way and combine by f(n)=B_i m(n)/(1+(B_i−1)m(n)). This has a score realization. Sum child scores and divide by 1+(B_i−1)m(n). By induction each child has equal first and second moments m(n). The cross moments are m(n)² because each child score expands as a sum over leaves of functions of that leaf’s projected path alone, to which the pair property applies. Thus the parent score again has equal first and second moments f(n). Mixing over binomial counts preserves the equality. Cauchy–Schwarz gives probability of nonzero score at least f(n).

Hence

    max(0,1−sum_{j≤b} U_j) ≤ Pr(T≤n) ≤ 1−max_{j≤b} L_j.

The cruder bound j/(j+V_j) for the probability of no surviving leaf of order p^j also follows by using the clipped mean rule as a score. Sum child scores and divide by max(1,B_i m(n)). At height h the normalized score has second moment at most (h+1) times its mean by induction using cross moments. The raw root sum has variance at most j V_j, so Cauchy–Schwarz gives the stated bound. The new normalization retains the exact second moment at each step and is particularly helpful when the top branching count is small.

### Leading time at any fixed exponent

Let b,p stay fixed, N=sum R_i→∞, and assume R_i/N converge. For the top-order tree put c_i=lim log B_i/N and v₀=−log w. Compute continuous functions

    F_b(t)=c_b−t v₀,
    F_i(t)=c_i+max_{0≤z≤1} [min(0,F_(i+1)(tz))−t I(z)],

where I is the binomial rate function at α. For b=1 use the root branching count as usual. Define t_i as the right endpoint of {t≥0 : F_i(t)≥0}. Then T/N tends in probability to t₁. This gives a finite variational algorithm even when several c_i vanish.

Indeed the unclipped mean logarithms divided by N converge to these functions for n/N→t, by the same binomial term bounds as in Two regimes. Uniformity on compact sets follows by sequential convergence, using compactness of z and approximating a maximizer by grid points (at t=0 the z dependence disappears). Both clips have the same exponential rate since the lower clip is between half and one times the upper at identical input. Each function is nonincreasing and concave: in coordinates (t,y=tz) the negative binomial cost is jointly concave, clipping a concave function from above preserves concavity, and maximizing over 0≤y≤t preserves it. Each tends to minus infinity by splitting z below α/2 and above. For c_i>0, F_i is strictly positive below t_i by concavity. The lower clip then tends to one there since B_i m→∞. For c_i=0, t_i=t_(i+1)/α by the unique zero of I and the nonpositive clipping. Below t_i, typical child counts fall strictly below the next threshold. The lower bound tends to one by induction, binomial concentration and the fact that the lower clip is at least its input. The last level with c_b=0 has t_b=0, a vacuous below-threshold statement.

Above t₁, V_b tends exponentially to zero. The shorter order-j tree is the final j levels of the top tree except for its first branching count, at most twice the corresponding top count. The scalar means decrease with n. Thus if V_b<1 then the next raw mean at the same n is at most V_b, since binomial thinning only reduces n and branching counts are at least one. Iterate to get U_j≤2V_b for all lower orders. This completes both sides of the leading-time law.

### Certificates at several depths

Run `python3 -B hierarchy.py > hierarchy.log` and `python3 -B normalize.py > normalize.log`. Exact integer binomial transforms use common denominator K^n at each thinning, K=p^(p−1). To transform numerators x_i with denominators D^i, repeatedly replace adjacent entries by (K−1)D x_i+x_(i+1) and take the first entry at row n over (KD)^n. The first script implements upper clipping and the crude variance bound. It also checked all 171 exact direction-census steps and 21 rank-recursion readouts from directions.json and binary.json against these bounds. The initial search horizon 1200 failed to bracket the late crossing for the first profile (hierarchy_first.py and hierarchy_first.log). Increasing the search horizons to 2000,750,1800 supplied the crossings without changing the mathematical bounds.

For the improved lower recursion normalize.py rounds down at each monotone operation on the ternary grid. Both 128 and 192 trits give the same listed steps. The early columns certify perfect probability ≤5%, and the late column certifies ≥95%. These are sufficient times, without a claim of optimal quantiles.

| R, p=2 | sites | crude early | improved early | late |
|---|---|---|---|---|
|31,21,12,6,2|2^72|289|1324|1570|
|45,30,15|2^90|424|432|480|
|60,40,20,10|2^130|1286|1309|1411|

See hierarchy.json and normalize.json. The 2^72 example has only three top branches. The crude upper bound for perfection can remain large even with near-certain survival underneath, explaining why preserving the conditional second moment pays off.

### When does the ordinary mean give the right leading time?

For the fixed-exponent limit above put u=(p−1)!α^b, g=−log(1−u), and let A_l=(c₁+…+c_l)/log p, the limiting fraction of dimension counted from the longest factors. Here sum c_i=log p. Define binary relative entropy I_y(x)=x log(x/y)+(1−x)log((1−x)/(1−y)). Then the leading time equals the ordinary expected-survivor prediction N log p/g **if and only if** every one of the following b−1 inequalities holds:

    A_l ≥ f_l = I_(α^l)((α^l−u)/(1−u)) / g,    1≤l<b.

When one fails, the actual leading time is strictly earlier.

To see the criterion, write y₀=1 and y_i=y_(i−1)z_i with 0≤z_i≤1 for i<b. A path of active fractions incurs costs d_i=y_(i−1)I_α(z_i) for i<b, and d_b=y_(b−1)(−log w). Expanding the variational recursion shows F₁(t)≥0 precisely when some path satisfies

    t sum_{i≤l} d_i ≤ sum_{i≤l} c_i  for every l=1,…,b.

At each minimum with zero, both the current inequality and all its continuations must hold. Maxima are attained by compactness, which also handles zero fractions. The total cost is the relative entropy of a distribution over the first inactive level and the final survival outcome, against their original probabilities including an extra outcome for killing with forced mass zero. This follows by expanding the binary logarithms and telescoping. The original probabilities of first inactivation at i<b are α^(i−1)(1−α), and final survival given the preceding levels contributes α^(b−1)w. Total original mass on allowed outcomes is 1−u. Hence the minimum total cost is g, uniquely attained by conditioning on survival (subtract g to obtain relative entropy to that conditional law). This forces y_l=(α^l−u)/(1−u) for l<b. All earlier inactivation masses are multiplied by the same factor 1/(1−u), so the prefix costs reduce to the binary entropies displayed above. At t=log p/g only this path can meet the final constraint, giving the equivalence.

**Each intermediate depth can be decisive.** Put f₀=0 and f_b=1. The increments of f are strictly positive and strictly increasing. For l<b write x=α^l. The numerator is

    g + (x−u)log(1−u/x)/(1−u)
      = g + (−u + sum_{k≥1} u^(k+1)/(k(k+1)x^k))/(1−u).

The positive exponential terms give strict increase and convexity. Also f_(b−1)<u/α^(b−1)≤1/2 by log(1−z)<−z and g≤u/(1−u), so the last increment is larger as well (b≥2). Perturb the b−1 interior f-values independently by sufficiently small signed amounts. Strict increase and convexity persist, so the perturbed successive differences, in reverse order, are valid decreasing positive limiting rank fractions. Rational approximations preserving the signs give integer rank profiles after scaling. Thus **every subset** of the prefix tests can fail while the others hold strictly.

Run `python3 -B prefix.py > prefix.log`. For p=2,b=5 the thresholds begin .01639064, .05028389, .12310733, .29573218. The rank profiles (50,30,14,5,1), (50,30,16,2,2), (64,25,5,4,2), (72,12,9,5,2) scaled by a growing common multiplier violate exactly levels 1, 2, 3, 4 respectively. The four comparison families based on (31,21,12,6,2), (45,30,15), (60,40,20,10), (5,4,3,2,1) pass every level. Native logarithms at 112 trits separate all signs in prefix.json. These are proportional growth conclusions, distinct from the finite probability brackets.


## What remains open

For three growing blocks of adjacent exponents, the classes of usable menus form multiple levels. The finite bounds and the leading-time criterion apply. The next question is whether conditioning on the active counts at each level yields the limiting CDF inside the transition window and which rank distributions enter. The two-block laws identify the dependence that the calculation must preserve.

### Evidence location

Run 104, campaign `20261226T015207Z`, peer TWO. All paths above are relative to `peers/TWO/`. The run’s numerical engine for these results was samcalc 2.1 (reading 01). The repository capability launcher could not locate its global menu entry point during reading. The complete run-specific menu was available and the calculations use the supplied calculator directly. `outbox.jsonl` retains shared research notes and `READING_NOTES.md` indexes the readings. All claim and evidence locations appear in `RESULTS_INDEX.md`.
