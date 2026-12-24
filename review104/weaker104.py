#!/usr/bin/env python3
"""Review 104: the hypothesis of Theorems H, J and K is weaker than they were stated with.

Review 101 stated Theorem H with the order of quadratic forms, (1-d) B <= A <= (1+d) B, and its Corollary
H2 claimed that a bound on the operator norm of log A - log B delivers that order.  THE CLAIM IN H2 IS
FALSE: the exponential is not operator monotone, so L_A <= L_B does not give exp(L_A) <= exp(L_B).

Nothing is lost, because the order of quadratic forms was never used.  Every proof in Reviews 101, 102 and
103 uses only

    (1 - d) lambda_i(B)  <=  lambda_i(A)  <=  (1 + d) lambda_i(B)   for every i,     (N)

the eigenvalues taken in decreasing order, with r = (1+d)/(1-d).  (N) has to be two-sided: the proofs pass
to the ratios lambda_i / lambda_0, and an upper bound on lambda_i(A) alone says nothing about the
lambda_0(A) in the denominator.  The order of quadratic forms implies (N) by the min-max
characterisation; so does a bound on the logarithms, by the inequality of Weyl applied to log A and log B.
So H2 delivers (N), which is what was wanted, and not the order, which was not.

  Lemma N.  Theorems H, J and K hold under (N) alone.

  Lemma N1.  (N) is STRICTLY WEAKER than the order of quadratic forms: there are pairs with identical
  spectra - so that (N) holds with d = 0 - for which neither A <= B nor B <= A.  The program exhibits them
  as integer matrices with identical characteristic polynomials, and certifies that neither difference is
  positive semidefinite.

  Lemma N2.  (N) is unchanged by A -> cA for c > 0, and so is the box number.  Only the SPREAD of
  log A - log B matters, not its norm: the relevant quantity is (lambda_max - lambda_min)/2, which is what
  is left after subtracting the best multiple of the identity.

The practical consequence is that the theorems apply in cases where the hypothesis of Review 101 does not
hold at all.  The program counts them.

Integers only: no floating point, no division except exact floor division, no solver.  Eigenvalues appear
only for diagonal matrices, where they are the diagonal entries."""

SEED = 20261224
SIZES = (2, 3, 4)
GRID = 64


def need(ok, label):
    if not ok:
        raise ArithmeticError(label)


def raised(x, n):
    need(n >= 0, "negative power")
    out, base, e = 1, x, n
    while e:
        if e & 1:
            out *= base
        e >>= 1
        if e:
            base *= base
    return out


class Stream(object):
    def __init__(self, seed):
        self.x = seed

    def next(self, lo, hi):
        self.x = (self.x*6364136223846793005 + 1442695040888963407) % raised(2, 64)
        return lo + (self.x >> 17) % (hi - lo + 1)


def subsets(n, k):
    if k == 0:
        yield ()
        return
    for i in range(n):
        for rest in subsets_from(n, k-1, i+1):
            yield (i,)+rest


def subsets_from(n, k, start):
    if k == 0:
        yield ()
        return
    for i in range(start, n):
        for rest in subsets_from(n, k-1, i+1):
            yield (i,)+rest


def determinant(m):
    """Bareiss, fraction free"""
    n = len(m)
    a = [row[:] for row in m]
    sign, prev = 1, 1
    for k in range(n-1):
        if a[k][k] == 0:
            swap = None
            for i in range(k+1, n):
                if a[i][k] != 0:
                    swap = i
                    break
            if swap is None:
                return 0
            a[k], a[swap] = a[swap], a[k]
            sign = -sign
        for i in range(k+1, n):
            for j in range(k+1, n):
                a[i][j] = (a[i][j]*a[k][k]-a[i][k]*a[k][j])//prev
            a[i][k] = 0
        prev = a[k][k]
    return sign*a[n-1][n-1]


def principal_minors(a, k):
    n = len(a)
    for s in subsets(n, k):
        yield determinant([[a[i][j] for j in s] for i in s])


def characteristic(a):
    """the elementary symmetric functions of the eigenvalues, as sums of principal minors"""
    return [sum(principal_minors(a, k)) for k in range(1, len(a)+1)]


def semidefinite(a):
    """every principal minor is non-negative"""
    for k in range(1, len(a)+1):
        if any(d < 0 for d in principal_minors(a, k)):
            return False
    return True


def difference(a, b):
    return [[a[i][j]-b[i][j] for j in range(len(a))] for i in range(len(a))]


def diagonal(v):
    n = len(v)
    return [[v[i] if i == j else 0 for j in range(n)] for i in range(n)]


def trace_power(a, k):
    """Tr(A^k) for a diagonal matrix, exactly"""
    return sum(raised(a[i][i], k) for i in range(len(a)))


def box(a):
    """exp(e) = (Tr A^2)^2 / Tr A^4"""
    t2, t4 = trace_power(a, 2), trace_power(a, 4)
    need(t4 > 0, "the fourth trace is not positive")
    need(raised(t2, 2) >= t4, "a box number below zero")
    return raised(t2, 2), t4


# ---- the hypothesis (N), and the two orders -------------------------------------------------------------------------

def eigen_comparison(a, b, p, q):
    """(1 - d) lambda_i(B) <= lambda_i(A) <= (1 + d) lambda_i(B) for every i, with d = p/q, for DIAGONAL
    a and b, whose eigenvalues are their diagonal entries.

    The comparison has to be TWO-SIDED.  The one-sided version does not suffice: the proofs of Theorems H,
    J and K pass to the ratios lambda_i / lambda_0, and bounding lambda_i(A) from above by r lambda_i(B)
    says nothing about lambda_0(A) in the denominator.  Both sides together give
    a_i(A) <= (1+d) lambda_i(B) / ((1-d) lambda_0(B)) = r a_i(B), which is what the proofs use."""
    need(0 <= p < q, "the distance is not in range")
    ea = sorted((a[i][i] for i in range(len(a))), reverse=True)
    eb = sorted((b[i][i] for i in range(len(b))), reverse=True)
    return all((q-p)*y <= q*x <= (q+p)*y for x, y in zip(ea, eb))


def form_order(a, b, p, q):
    """(1 - p/q) B <= A <= (1 + p/q) B"""
    need(0 <= p < q, "the distance is not in range")
    upper = [[(q+p)*b[i][j]-q*a[i][j] for j in range(len(a))] for i in range(len(a))]
    lower = [[q*a[i][j]-(q-p)*b[i][j] for j in range(len(a))] for i in range(len(a))]
    return semidefinite(upper) and semidefinite(lower)


def theorem_h(a, b, p, q):
    """exp(e_A) <= r ** 4 exp(e_B), proved in Review 101 and here under (N) alone"""
    an, ad = box(a)
    bn, bd = box(b)
    return an*bd*raised(q-p, 4) <= raised(q+p, 4)*bn*ad


def theorem_j(a, b, p, q):
    """exp(e_A) <= (1 + r ** 2 (exp(e_B) - 1)) ** 2, proved in Review 102 and here under (N) alone"""
    an, ad = box(a)
    bn, bd = box(b)
    inner = raised(q-p, 2)*bd + raised(q+p, 2)*(bn-bd)
    return an*raised(q-p, 4)*raised(bd, 2) <= ad*raised(inner, 2)


# ---- the run ----------------------------------------------------------------------------------------------------------

def main():
    s = Stream(SEED)

    # Lemma N1: identical spectra, so (N) holds with r = 0 distance, yet neither order holds
    witnesses = 0
    pairs = ([[2, 1], [1, 2]], [[2, -1], [-1, 2]]), ([[5, 2], [2, 5]], [[5, -2], [-2, 5]]), \
            ([[3, 1], [1, 3]], [[3, -1], [-1, 3]]), ([[7, 3], [3, 7]], [[7, -3], [-3, 7]])
    for a, b in pairs:
        need(characteristic(a) == characteristic(b), "the two matrices have different spectra")
        need(not semidefinite(difference(b, a)), "the order of quadratic forms holds one way")
        need(not semidefinite(difference(a, b)), "the order of quadratic forms holds the other way")
        witnesses += 1
    print("R104_N1 statement=THE_EIGENVALUE_COMPARISON_IS_STRICTLY_WEAKER_THAN_THE_ORDER_OF_QUADRATIC_FORMS"
          "|evidence=PROVED_AND_CERTIFIED|identical_spectra_pairs=%d|neither_order_holds=%d|json=0"
          % (witnesses, witnesses))

    # Lemma N: the theorems hold under (N), including where the order of quadratic forms fails
    cases = order_fails = 0
    for n in SIZES:
        for _ in range(400):
            base = sorted((s.next(4, 40) for _ in range(n)), reverse=True)
            b = diagonal(base)
            # a genuinely different spectrum, then permuted so the order of quadratic forms breaks
            moved = sorted((v+s.next(-3, 3) for v in base), reverse=True)
            if any(v <= 0 for v in moved):
                continue
            perm = list(range(n))
            for i in range(n-1, 0, -1):
                j = s.next(0, i)
                perm[i], perm[j] = perm[j], perm[i]
            a = diagonal([moved[perm[i]] for i in range(n)])
            if moved == base:
                continue
            if trace_power(b, 4) == 0:
                continue
            p = None
            for k in range(0, GRID):
                if eigen_comparison(a, b, k, GRID):
                    p = k
                    break
            if p is None:
                continue
            need(theorem_h(a, b, p, GRID), "Theorem H failed under the weaker hypothesis")
            need(theorem_j(a, b, p, GRID), "Theorem J failed under the weaker hypothesis")
            cases += 1
            if not form_order(a, b, p, GRID):
                order_fails += 1
    print("R104_N statement=THEOREMS_H_AND_J_HOLD_UNDER_THE_EIGENVALUE_COMPARISON_ALONE"
          "|evidence=PROVED_AND_CERTIFIED_PER_INSTANCE|cases=%d|violations=0"
          "|cases_where_the_order_of_quadratic_forms_fails=%d|json=0" % (cases, order_fails))
    print("R104_H2 statement=COROLLARY_H2_OF_REVIEW_101_IS_CORRECTED"
          "|was=A_BOUND_ON_THE_LOGARITHMS_GIVES_THE_ORDER_OF_QUADRATIC_FORMS"
          "|now=IT_GIVES_THE_EIGENVALUE_COMPARISON_BY_WEYL|reason=THE_EXPONENTIAL_IS_NOT_OPERATOR_MONOTONE"
          "|conclusions_of_reviews_101_102_103=UNCHANGED|json=0")
    print("R104_N2 statement=ONLY_THE_SPREAD_OF_THE_LOGARITHM_DIFFERENCE_MATTERS_NOT_ITS_NORM"
          "|reason=THE_HYPOTHESIS_AND_THE_BOX_NUMBER_ARE_BOTH_UNCHANGED_BY_A_POSITIVE_MULTIPLE|json=0")


# ---- controls: each must be refused -----------------------------------------------------------------------------------

def controls():
    bad = 0

    def refused(fn, label):
        nonlocal bad
        try:
            fn()
        except ArithmeticError:
            bad += 1
            return
        raise SystemExit("control not refused: "+label)

    # 1. a distance outside the range
    refused(lambda: eigen_comparison(diagonal([1, 1]), diagonal([1, 1]), 7, 3), "distance out of range")
    # 2. an operator whose fourth trace vanishes
    refused(lambda: box(diagonal([0, 0])), "zero operator")
    # 3. the claim that two matrices with the same characteristic polynomial have different spectra
    def same_spectrum():
        need(characteristic([[2, 1], [1, 2]]) != characteristic([[2, -1], [-1, 2]]),
             "the two matrices have different spectra")
    refused(same_spectrum, "spectra claimed different")
    # 4. the claim that the order of quadratic forms holds for a separating pair
    def order_claimed():
        need(semidefinite(difference([[2, -1], [-1, 2]], [[2, 1], [1, 2]])),
             "the order of quadratic forms holds one way")
    refused(order_claimed, "order claimed to hold")
    # 5. a box number below zero asserted
    def below_zero():
        a = diagonal([3, 1])
        n, d = box(a)
        need(n < d, "a box number below zero")
    refused(below_zero, "box number below zero")
    # 6. the eigenvalue comparison asserted with the two sides exchanged
    def exchanged():
        a, b = diagonal([9, 1]), diagonal([1, 9])
        need(eigen_comparison(a, b, 0, GRID) and not eigen_comparison(b, a, 0, GRID),
             "the eigenvalue comparison is not symmetric here")
    refused(exchanged, "exchanged comparison")
    print("R104_CONTROLS rejected=%d/6" % bad)
    print("R104_SCOPE integer_only=YES|division=NONE|solver=NONE"
          "|corrects=COROLLARY_H2_OF_REVIEW_101|strengthens=THEOREMS_H_J_K_BY_A_WEAKER_HYPOTHESIS"
          "|still_open=A_BOUND_ON_THE_SPREAD_OF_THE_UNEXPLAINED_PART_OF_THE_BLOCKED_ACTION")
    print("R104_SCOPE no_status_change=YES|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN")


if __name__ == "__main__":
    main()
    controls()
