# The eventual unimodality conjecture of Stanley and Zanello

[Original question / 原题](https://arxiv.org/abs/1711.10033)

**Theorem.** Fix k≥5. For every sufficiently large m (depending only on k) and every integer b≥k−2 for which

    r = [k(m−k) − (k−2)(b−k+2)]/2

is a nonnegative integer, the polynomial

    F(q) = [m choose k]_q − q^r [b choose k−2]_q

has nonnegative unimodal coefficients if and only if r≠1. Here brackets denote Gaussian binomial coefficients. This is Conjecture 1.1(iv) of Stanley and Zanello, with its original quantifiers and parity condition. It gives no numerical threshold for m. The authors proved k≤5 in the original paper, and Koutschan, Uncu and Wong proved the next two cases. [Original conjecture](https://arxiv.org/abs/1711.10033) · [Results for k=6,7](https://arxiv.org/abs/2302.04067)

Write L=m−k, d=k−2 and B=b−d. Let G(k,L)=[L+k choose k]_q, so that 2r+dB=kL. Both terms of F are symmetric about kL/2, treating missing coefficients as zero. It suffices to prove that the first differences of F are nonnegative up to degree ⌊kL/2⌋, with coefficients before degree zero set to zero. The argument treats every B≥0 at once.

**Uniform first and second differences.** Write `ΔH(t)=[q^t](1−q)H(q)` and similarly `Δ²H(t)=[q^t](1−q)²H(q)`. Let f_k be the density of the sum of k independent uniform random variables on [0,1]. For j=1,2 and integers 0≤t≤kL+1,

    Δ^j G(k,L)(t) = (L^(k−j−1)/k!) f_k^(j)(t/L) + O_k(L^(k−j−2)).    (1)

Here and below L≥1. To verify uniformity, consider A(q)=(1−q)^j/∏_(i=1)^k(1−q^i). The pole at 1 has order k−j with leading coefficient 1/k! when expanded in powers of 1−q. Every other pole has order at most ⌊k/2⌋. Partial fractions therefore give, for h≥0 and e=k−j−1,

    [q^h]A(q) = h^e/(k! e!) + O_k((1+h)^(e−1)).

Indeed ⌊k/2⌋−1≤e−1 for k≥5 and j≤2. Negative-index coefficients vanish. Multiply A(q) by ∏_(i=1)^k(1−q^(L+i)) and use inclusion-exclusion. In the term for a subset J, the index h=t−|J|L−∑_(i∈J)i differs from t−|J|L by a bounded quantity. Replacing the leading power h₊^e by (t−|J|L)₊^e costs O_k(L^(e−1)) uniformly, including at a breakpoint. Here x₊=max(x,0). The resulting leading sum after division by L^e/k! is

    (1/e!) ∑_(a=0)^k (−1)^a binom(k,a) (t/L−a)₊^e = f_k^(j)(t/L).

The last identity follows by differentiating the usual inclusion-exclusion formula for the volume of {u∈[0,1]^k : ∑u_i≤x}. This proves (1). The authors previously obtained fixed-width coefficient estimates and central first-difference asymptotics at fixed offsets for even k. Alpoge used derivatives of the same density for a different partition-unimodality problem. We use a uniform second-difference estimate on a neighborhood of the center to dominate every admissible shifted Gaussian polynomial of width k−2. [Stanley and Zanello, Theorems 2.4 and 2.6](https://math.mit.edu/~rstan/papers/qbc.pdf) · [Alpoge's earlier use of the density](https://doi.org/10.1016/j.jcta.2014.03.004)

**The smaller polynomial.** Uniformly for t≤kL/2 and all admissible b,

    |Δ G(d,B)(t−r)| = O_k((1+L)^(k−4)).                               (2)

After cancellation of 1−q, the reciprocal denominator is 1/∏_(i=2)^d(1−q^i). Its h-th coefficient counts partitions into parts 2 through d and is O_d((1+h)^(d−2)): choose the multiplicities of parts 2,…,d−1, and the remaining multiplicity is determined. The numerator produces at most 2^d translated counts, with each nonnegative index bounded by kL/2. This proves (2).

**The center and the interior.** The density f_k is symmetric about k/2 and has strictly positive derivative on (0,k/2). To see the strict sign, start with the triangular density f₂ and use f'_j(x)=f_(j−1)(x)−f_(j−1)(x−1), with densities zero off their support. For 0<x<j/2 the first argument is nearer the center of f_(j−1), and its density is positive. Induction gives the claim. Also

    f''_k(k/2) = −2 f'_(k−1)((k−2)/2) < 0.

Continuity gives δ>0 and a positive constant such that f''_k is bounded above by a strictly negative value throughout [k/2−2δ,k/2+2δ]. Take δ small enough that k/2−δ>1/2. By (1), Δ²G(k,L)(t)≤−c_k L^(k−3) across this neighborhood for large L. Put h=⌊kL/2⌋. At t=h+1, symmetry gives Δ²G(h+1)=−2ΔG(h) if kL is even and −ΔG(h) if kL is odd. Consequently ΔG(h)≥(c_k/2)L^(k−3). Moving from h towards the left, first differences can only increase inside this neighborhood. Thus estimate (2) is dominated all the way from (k/2−δ)L to h.

On the compact interval 1/2≤t/L≤k/2−δ, the positive continuous f'_k has a positive minimum. Formula (1) now gives ΔG(k,L)(t)≥c'_k L^(k−2), which again dominates (2). The choices of δ and the required lower threshold for L depend only on k.

**The left endpoint.** For 0≤t≤L/2 the numerator factors of G(k,L) begin above t. Its first difference is exactly the number of partitions of t into parts 2,…,k. If r>t there is no competing term. If r≤t then B=(kL−2r)/d≥(k−1)L/d>L, so the shifted first difference is exactly the number of partitions of t−r into parts 2,…,d. For r=0 include these partitions directly. For r≥2, append one fixed partition of r into twos and threes. This is an injection into the partitions counted by the larger first difference. All endpoint differences are therefore nonnegative when r≠1. Together with symmetry and the preceding two ranges this proves sufficiency.

For r=1 and L large, the first three coefficients of F are 1,0,1, the exception already noted by Stanley and Zanello. Thus F is not unimodal, proving necessity.

The theorem concerns eventual unimodality for each fixed width. The companion exact coefficient calculation is an independent check on selected widths and lengths. The proof uses no numerical conjecture or extrapolation. AI-assisted manuscript for independent review.


## Reproduce

- `python batch2-gaussian-check.py`
