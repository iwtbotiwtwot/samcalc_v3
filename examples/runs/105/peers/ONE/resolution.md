## ONE-40 | The precision price of driving two junctions together

Take exactly two junctions, maximum degree D≥3, sensor eccentricity ≤L, and fixed x=t+1/t with z=t² in (0,1/(100D)]. At five fixed distinct nonnegative common stiffnesses, the smallest maximum-coordinate gap between distinct rooted networks is Θ(z^{2L}). With independently controlled junctions, using the Cartesian product of the same five settings, the minimum gap between distinct labeled rooted networks improves to Θ(z^L). Constants can depend on the settings,D,t. In the common experiment labels are ignored. This is a worst-case rate as L grows. Closed coordinate error boxes of radius strictly less than half the minimum gap give certain nearest-candidate recovery.

**Where the loss happens.** Put the sensor midway between two junctions two edges apart. Put ordinary arm lengths n=L−2,n+1 at each junction. Compare with two short arms at one and two long at the other. With δ=r_{n+1}−r_n and a=x−r_n−r_{n+1}, the mixed incident sum S=x−1/R at equal load u is 2/(a+u), whereas the other is 1/(a+u+δ)+1/(a+u−δ). The difference is 2δ²/[(a+u)((a+u)²−δ²)]. The first-order signature cancels exactly, so the gap is O(z^{2L}) since δ=Θ(z^L). Under separate bounded controls differences are O(z^L). This gives both upper bounds.

**Uniform extraction of low moments.** All comparisons below are up to positive constants independent of L. S and R differences are comparable for fixed bounded controls: pivots are bounded above by x plus the largest load and below by the positive root bounds of ONE-46. In the formulas of ONE-27, S has reduced-matrix denominators (before pole cancellation) monic in u, degree at most two with bounded coefficients, since r_j<t and w_j≤1. Multiplying a difference by both denominators yields a polynomial of degree at most four. Its five sampled values control all its coefficients by fixed interpolation, hence the Laurent coefficients of the difference at infinity through u^−4 by division by monic bounded polynomials. With separate loads use the same argument in both variables: denominators are principal determinants with one variable per remaining junction, multiaffine with leading product coefficient one. After replacing loads by reciprocal variables and clearing powers, the denominator constant is one. The sampled grid controls the finitely many expansion coefficients used below. This argument avoids any dependence on pole separation.

**Reduction to one geometry.** A linear term detects a junction port. At a nonjunction the total mass is w_p or w_p+w_q as in ONE-27. Since successive weights decrease by a factor <z, unequal one- or two-term masses have gap at least a constant times z^L by canceling common terms first. A missing zero-distance case is distinguished by the linear term. For a tail port the constant then fixes its tail with the same precision by path increments. For a junction port the mass fixes the connector length d. In the exterior case the first four Laurent coefficients beginning at u^−1 are

    w_p,  −w_p λ₁,  w_p(λ₁²+w_d),  −w_p(λ₁³+2λ₁w_d+w_d λ₂).

Polynomial subtraction with bounded λ_i,w_d thus controls differences in w_pλ₁,w_p w_d,w_p w_dλ₂ once preceding quantities agree. A discrepancy in λ₁ for fixed d is detected at scale ≥z^L by the arm-sum bound ONE-23. If d itself differs, either λ₁ already differs sufficiently or the third coefficient detects w_p w_d. Indeed its difference is bounded by a constant times the measurement gap after correcting by the second coefficient. Finally the far-arm sum has length bound L−p−d and weight w_p w_d, again giving ≥z^L. At a junction port the analogous quantities are the constant, w_d and w_dλ₂. Thus only a connector interior needs more work.

With separate controls the connector terms w_p/(u₁+λ₁) and w_q/(u₂+λ₂) give their moments independently. The distance and arm-sum bounds give ≥z^L, completing that case. Separate controls on a tail or junction port identify orientation via the variable carrying the leading or linear term. For common controls with p=q, the first two moments of the equal-weight pair give its sum and squared difference up to the weight. Two different unordered pairs of λ values must differ in at least one sorted entry by ≥constant times z^{L−p}, using ONE-23. Thus either sums differ on that scale or squared spreads differ by at least its square, giving ≥constant times z^{2L} after weighting.

## ONE-41 | Why unequal distances cannot produce a worse exponent

Take p<q fixed within a comparison, varying freely with L. With w_p,w_q known, write each connector moment as w_p λ₁^j+w_q λ₂^j for j=1,2,3. Differences are controlled by the data gap. If only one λ changes, the first moment suffices. Otherwise let α,β be the first differing ordinary length indices on the two sides after padding to D entries with length-zero arms. Thus 0≤α≤L−p and 0≤β≤L−q. A change in λ corresponds, up to the common factor t(1−z), to a series

    A(z)=Σ a_j z^j/(1−z^{j+1}),      Σ |a_j|≤2D,

with a_j signed multiplicity differences and first nonzero a_α. Use B(z),b_β on the second side. A first nonzero coefficient dominates the tail at this z because all coefficients are integers bounded by 2D. In particular the changes have magnitudes comparable to z^α and z^β.

Put k=q−p. The first moment difference after removing the factor t(1−z)³ z^{p−1}/[(1−z^p)²(1−z^q)²] is

    E(z)=(1−z^q)² A(z)+z^k(1−z^p)² B(z).

Its coefficients have magnitude ≤16D, so any first nonzero coefficient dominates with tail relative to a unit leading term at most 16Dz/(1−z)<1/2. Unless p+α=q+β the first term already suffices. Hence write M=p+α=q+β and r=L−M≥0.

**Cubic moment range.** Put c=w_p/(w_p+w_q). Normalize by the total mass. The mean μ and third central moment c(1−c)(1−2c)(λ₁−λ₂)³ are bounded polynomial combinations of normalized raw moments. If the mean difference is at least half the second-side change, the first moment suffices. Otherwise the difference of the two signed spreads λ₁−λ₂ is at least half the second-side change by μ=λ₂+c(λ₁−λ₂). Since |s³−t³|≥|s−t|³/4 and w_q/w_p<z, the data gap is at least a constant times w_q z^{3β}. This suffices if q+3β≤2L.

**Remaining range.** Now β>q+2r. Strip off z^α from E. Through degree β its coefficients are those of

    f=(1−z^q)² A₀+(1−z^p)² B₀,

where A₀=Σ a_{α+i}z^i, B₀=Σ b_{β+i}z^i have degree ≤r and nonzero constants. Indeed the next harmonic from B first occurs at degree β+1 with coefficient b_β, and that from A occurs strictly later. If q≤r then deg f≤2q+r≤q+2r. Either f has a nonzero term there or the next harmonic survives. Even in the latter case the total exponent in the weighted moment is p−1+α+β+1=M+β≤2L.

If q>r, f cannot vanish through degree q+2r. For 2p≤r, that vanishing would force the polynomial identity (1−2z^q)A₀+(1−z^p)²B₀=0 whenever 2q>q+2r. More generally the same identity follows by keeping degrees only through q+r, since 2p+r≤q+r and 2q>q+r. Coprimality then forces B₀ divisible by 1−2z^q, impossible. For 2p>r divide out the largest common power of two of all coefficients of A₀,B₀ and reduce modulo two. Vanishing through r forces A₀=B₀ modulo two, since the first shifts occur at 2p and 2q. The sum reduces to (z^{2p}+z^{2q})A₀. For p≤r its first surviving term is at most 2p+r≤q+2r. For p>r the original integer coefficient at degree p is simply −2B₀(0) before reduction, also impossible. This settles the lower bound without any generic separation hypothesis.

**Exploratory route.** Before the parity argument, shiftcheck.py tested truncated coefficient-column independence by elimination modulo 1009 over 1≤r≤50, r<q≤floor(3r/2), q−floor(r/2)≤p≤r. It printed no rank failures (empty shiftcheck.log). The parity argument covers the entire required range.

## ONE-42 | Direct measurement and the recovered tiny gap

Run python3 -B rate_fixed.py. For t=1/20, D=3 the script uses L=4,16,64,256,1024. It sets one junction's extra u to 0 or 1 and the other to zero. The difference of incident sums for the two trees in ONE-40 is

    δ(u+δ)(2a+u)/[a(a−δ)(a+u)(a+u+δ)].

Multiply by both responses to get the port gap. The first script rate.py used u+2δ in place of u+δ. Its direct exact check failed immediately (rate.log), leading to the corrected common denominator. The corrected check uses independent exact fractions through L=64. All five sizes use 100-trit scaled intervals and the cancellation-free path increment δ=t(1−z)² z^n/[(1−z^{n+1})(1−z^{n+2})].

rate_fixed.log records L,u,whether direct interval subtraction contained zero, the positive gap and the gap divided by z^{(2−u)L} as scientific lower/upper mantissas and exponent. At L=1024 common loading gives [3.8396864326005740,3.8396864326005741]×10^−5328 and the single extra unit gives [1.4486887101526009,1.4486887101526010]×10^−2667. Both direct subtractions were unresolved there. The numerical benefit of changing representation and the physical benefit of breaking symmetry are separate effects.
