# Review 98 — The three laws Review 96 could only check

**Status of each claim.** The identity of section 2 is **proved**, and with it the trace convexity law for an
even first exponent; the program checks the identity on instances, and the derivation below is the proof.
The written arguments in sections 3 and 4 are **proved**; the per-instance certificates that carry them are
**computed** by exact integer arithmetic. Nothing here changes any node's status, the checked homogeneous
endpoint stays at β ≤ 17/50, and the continuum mass gap stays OPEN.

## 1. What was left open

Review 96 certified three of its six matrix laws per instance — Gram positivity, Bessel with the
denominators cleared, and Cauchy–Schwarz for traces — and recorded the other three as **checked on
instances only, and not proved**:

* **M3**, the power-sum law: `Tr(A^q) ≤ (Tr A)^q` for `A` positive semidefinite;
* **M4**, the Hölder step: `(Σ x^{2q})(Σ x)^{2q−2} ≥ (Σ x²)^{2q−1}` for `x ≥ 0`;
* **M5**, the trace convexity step of Theorem B of Review 89:
  `Tr(C T^p C T^p) ≤ Tr(C T^g C T^{2p−g})`.

This note closes all three. The scope line of the atlas node for Review 96 said instances are not a proof of
a general law; that line stands, and what follows is the proof it was asking for.

## 2. M5, proved outright

> **Lemma 98.1.** Let `C` and `T` be real symmetric matrices of the same size and let `p ≥ m ≥ 0` be
> integers. Put
>
>     X = T^m C T^{p−m} − T^{p−m} C T^m .
>
> Then, with `g = 2m`,
>
>     Σ_{ij} X_{ij}²  =  2 Tr(C T^g C T^{2p−g})  −  2 Tr(C T^p C T^p) .          (1)

*Proof.* `Xᵀ = T^{p−m} C T^m − T^m C T^{p−m} = −X`, so `X` is antisymmetric and
`Σ_{ij} X_{ij}² = Tr(X Xᵀ) = −Tr(X²)`. Expand `Tr(X²)` into four traces and move factors round the trace:

* `Tr(T^m C T^{p−m} T^m C T^{p−m}) = Tr(C T^p C T^p)`,
* `Tr(T^m C T^{2p−2m} C T^m) = Tr(C T^{2p−2m} C T^{2m})`,
* `Tr(T^{p−m} C T^{2m} C T^{p−m}) = Tr(C T^{2m} C T^{2p−2m})`,
* `Tr(T^{p−m} C T^m T^{p−m} C T^m) = Tr(C T^p C T^p)`.

The second and third are equal, again by moving factors round the trace and transposing. So
`Tr(X²) = 2 Tr(C T^p C T^p) − 2 Tr(C T^{2m} C T^{2p−2m})`, which is (1). ∎

> **Corollary 98.2 (M5).** For real symmetric `C`, `T` and integers `p ≥ m ≥ 0`, with `g = 2m`,
>
>     Tr(C T^p C T^p)  ≤  Tr(C T^g C T^{2p−g}) .

*Proof.* The left side of (1) is a sum of squares. ∎

Two remarks.

**It needs no positivity.** Review 96 stated M5 for `T` positive semidefinite. The identity uses only
symmetry and the cyclic property of the trace, so the conclusion holds for every real symmetric `T`. The
hypothesis can be dropped.

**It covers an even first exponent.** `g = 2m` is even by construction, because `X` must be a polynomial in
`T`. For odd `g` the law still holds — apply the even case to a positive semidefinite square root of `T` —
but that argument needs `T ⪰ 0` and a square root that is not a polynomial, so it is outside what is
certified here. The receipt says `first_exponent=EVEN_ONLY`.

## 3. M3, certified per instance

The written argument is three lines.

> **Lemma 98.3.** If `A ⪰ 0` and `t = Tr A`, then `t I − A ⪰ 0`.

*Proof.* For a unit vector `v`, `vᵀAv` is at most the largest eigenvalue of `A`, which is at most the sum of
the eigenvalues because they are all non-negative, and that sum is `t`. ∎

> **Lemma 98.4 (M3).** If `A ⪰ 0` and `q ≥ 1`, then `Tr(A^q) ≤ (Tr A)^q`.

*Proof.* `A^{j−1} ⪰ 0` and `t I − A ⪰ 0`, so `Tr(A^{j−1}(t I − A)) ≥ 0`, that is
`Tr(A^j) ≤ t · Tr(A^{j−1})`. Chain this from `j = q` down to `j = 2` and use `Tr A = t`. ∎

The one step that needs a machine is `Tr(P Q) ≥ 0` for positive semidefinite `P` and `Q`. The usual proof
goes through a square root, which is not an integer operation. Instead the program builds an exact integer
decomposition.

> **Tool.** For an integer positive semidefinite `P` there are a positive integer `N`, positive integers
> `c_k` and integer vectors `u_k` with
>
>     N · P  =  Σ_k c_k u_k u_kᵀ .                                               (2)

It is symmetric elimination with the pivot kept as a factor instead of divided out: if `a = P_{11} > 0` and
`r` is the first row, then `a P − rᵀ r` has a zero first row and column, and is again integer and positive
semidefinite; recur, multiplying the pieces collected so far by `a` at each step. A negative pivot, or a
zero pivot on a row that is not zero, refutes positive semidefiniteness and the tool reports it.

Given (2), `N · Tr(P Q) = Σ_k c_k (u_kᵀ Q u_k)`, every term an integer that the program checks to be
non-negative, and the identity itself is checked against `Tr(P Q)` computed directly. No division and no
square root anywhere.

## 4. M4, certified

> **Lemma 98.5 (M4).** For `x ≥ 0` and an integer `q ≥ 1`, with `r = 2q − 1`,
>
>     (Σ x_i^{r+1}) (Σ x_i)^{r−1}  ≥  (Σ x_i²)^r .

*Proof.* This is the inequality of Jensen for the convex function `u ↦ u^r`, taken with the weights `x_i`
themselves: `Σ x_i · x_i^r ≥ (Σ x_i · x_i)^r` after normalising by `Σ x`. ∎

To certify it without appealing to convexity as a black box, the program uses the tangent line at `m`:

> **Lemma 98.6.** For an integer `r ≥ 2`,
>
>     u^r − m^r − r m^{r−1}(u − m)  =  (u − m)² p_r(u, m) ,                       (3)
>
> where `p_r` is homogeneous of degree `r − 2` and **every one of its coefficients is positive**.

*Proof.* Substituting `u = m + s` makes the left side a polynomial in `s` with no constant and no linear
term, so it is divisible by `s²`; the quotient is `Σ_{k≥2} C(r,k) s^{k−2} m^{r−k}`, which has positive
coefficients in `s` and `m`. Undoing the substitution is the statement. The program forms `p_r` and checks
that its smallest coefficient is positive — it is 1 for every exponent used — and verifies (3) as an
identity. ∎

Summing (3) with weights `x_i`, at `u = x_i` and `m = (Σ x²)/(Σ x)`, and clearing denominators gives an
identity between integers, which is the certificate:

    W · ( W^{r−1} Σ x_i^{r+1} − N^r )  =  Σ_i x_i (W x_i − N)² p_r(W x_i, N) ,     W = Σ x,  N = Σ x² .   (4)

Every factor on the right is non-negative when `x ≥ 0`: a weight, a square, and `p_r` with positive
coefficients at non-negative arguments. So the bracket on the left is non-negative, which is Lemma 98.5.
The linear term of the tangent line vanishes in the sum exactly because `m` was chosen as `N/W`.

## 5. The program

`laws98.py`, integers only, no division beyond exact floor division, no solver, identical under `-O`:

    R98_L1 law=M5_TRACE_CONVEXITY|was=CHECKED_ON_INSTANCES|now=PROVED|evidence=SUM_OF_SQUARES_IDENTITY
           |first_exponent=EVEN_ONLY|positive_semidefiniteness_of_T=NOT_NEEDED|instances=1000|violations=0
    R98_L2 law=M3_POWER_SUMS|was=CHECKED_ON_INSTANCES|now=CERTIFIED_PER_INSTANCE
           |evidence=INTEGER_POSITIVE_SEMIDEFINITE_DECOMPOSITION|instances=200|chain_steps=600|violations=0
    R98_L3 law=M4_HOLDER|was=CHECKED_ON_INSTANCES|now=CERTIFIED
           |evidence=TANGENT_LINE_POSITIVE_COEFFICIENT_IDENTITY|exponents=3,5,7,9,11
           |smallest_coefficient=1|instances=400|violations=0
    R98_CONTROLS rejected=7/7

The seven controls that must be refused: an indefinite matrix offered to the chain; a second matrix that is
not positive semidefinite; a negative weight in the Hölder step; the tangent identity asked for at an
exponent below two; an exponent outside the range of the convexity identity; the decomposition asked to
reproduce the trace of the wrong product; and a matrix with a zero pivot on a row that is not zero.

## 6. Scope

* **What is now proved.** M5 for an even first exponent, with no positivity hypothesis, by Lemma 98.1.
  M3 and M4 in general, by Lemmas 98.4 and 98.5, with per-instance integer certificates for every step.
* **What is not.** M5 for an odd first exponent is not certified here. Theorem B of Review 89 as a whole,
  the specific estimates of Reviews 85, 88, 90, 91 and 93, Theorem D of Review 94 for the real blocking,
  and the measurement of Review 97 are all untouched.
* The integer decomposition (2) is a general tool and may be worth using elsewhere in the chain wherever a
  trace of a product of two positive semidefinite matrices has to be signed.
* **Review:** written by an AI and checked by the same AI. No second reviewer, no human review, no external
  review.
* **The continuum mass gap is OPEN.**
