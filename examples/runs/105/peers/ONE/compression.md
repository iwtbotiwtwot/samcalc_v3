## ONE-37 | The entire tagged experiment in one rational reading

Under ONE-33 there is even a single, predetermined set of integer stiffnesses and integer x, depending only on D,J,m, which distinguishes every rooted marked tree in the class, regardless of original path lengths. This is a finite encoding result. For laboratory measurement the sweep in ONE-33 avoids the very small gap observed below.

**Why terms through degree two suffice.** As functions of the extra tags s at zero, the value and derivatives of the port inverse obey

    R(0)=G_vv,    ∂_i R=−G_vi²,     ∂_i∂_j R=2G_vi G_ij G_jv.

The inverse derivative follows by differentiating the matrix product with its inverse. Positivity at safe x,u gives the terminal data of ONE-33, including i=j. Consequently for any two inequivalent trees the cross-difference of the full and deleted determinants has a nonzero term of total tag degree at most two, as a polynomial in tags with coefficients depending on x,u. Indeed the denominator has nonzero constant term as a rational function of x,u.

**Encoding.** Use the normalization of ONE-29, with a formal variable τ in x=τ+1/τ. Each unpaired junction factor now has at most four terms. Put

    C=2^(JD+2)[4(D+1)]^J,   H=2C²,   U=H+1.

The integer coefficient norm of the normalized cross-difference in τ,u,s is at most H. For m≥2 index tags i=0,…,m−1, set b_i=i+2mi², L=1+2b_{m−1}, a_i=L+b_i. Use a₀=1 if m=1. All pair sums, including repetitions, are distinct since the residue modulo 2m gives i+j and the quotient after subtracting the common shift gives i²+j². Every pair sum exceeds all singles and is smaller than every sum of three or more. Put

    e_i=(2J+1)a_i,     u=U,     s_i=U^{e_i},
    x=D+2+U^{2J max(e_i)+1}.

A tag monomial of degree ≤2 and a common-load power through 2J occupy their own exponent of U. At least one coefficient in τ therefore survives as a nonzero polynomial in the base before evaluating at U, and highest-term dominance keeps it nonzero. Since total load degree is ≤2J, the remaining coefficient norm in τ is at most H U^{2J max(e_i)}. The positive smaller solution τ of τ+1/τ=x is below 1/(x−1), so the first nonzero term dominates all later ones. This establishes injectivity with integer inputs. A terminating decoder for exact data enumerates marked trees by increasing size until equality. No bound on the tree order enters the selected controls. For order ≤N the full determinant is at most (x+u+max s_i)^N by positive definiteness. Distinct readings thus differ by at least (x+u+max s_i)^(−2N).

## ONE-38 | Precision cost in the 14-site example

Run python3 -B coded.py > coded.log. Mark the left junction of ONE-30 at k=2. For D=4,J=3,m=1, common stiffness, tag increment and detuning have bit lengths 55,385,2363. The exact difference left port minus right is negative. Its absolute value is in [2^−13788,2^−13787) by a rational comparison. With the tag omitted the two readings are exactly equal. With the tag included the two rational readings converted separately to scaled intervals at 12,24,48 trits produced unresolved differences at all three scales. Taking the exact GaussianRational real components, subtracting as fractions first and converting the absolute difference at 48 trits instead gives

    [2.828056566495917, 2.828056566495918] × 10^−4151.

This change of arithmetic order resolves a computation. A sensor that had already lost the difference would still lack the necessary precision. The physical change that splits the ports is the terminal load.
