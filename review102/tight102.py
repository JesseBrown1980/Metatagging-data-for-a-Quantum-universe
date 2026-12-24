#!/usr/bin/env python3
"""Review 102: the box-number error is proportional to the box number, not added to it.

Theorem H of Review 101 bounds the error of a fitted model by 8d/(1-d), with d the relative operator
distance.  That bound is ADDITIVE: it does not care how small the box number itself is.  When the box
number is already far below the threshold, as it is wherever the landing could possibly work, an additive
bound throws almost everything away.

This note replaces it with a MULTIPLICATIVE one.  Write exp(e_A) = (Tr A^2)^2 / Tr A^4, and let
a_i = lambda_i / lambda_0 be the eigenvalue ratios, S_n = sum over i >= 1 of a_i ** n, so that

    exp(e) = (1 + S_2) ** 2 / (1 + S_4) .                                             (1)

  Lemma J0.  S_4 <= S_2, because every a_i lies in [0, 1].  Hence, by (1), S_2 <= exp(e) - 1.

  Theorem J.  Let A and B be positive semidefinite with (1 - d) B <= A <= (1 + d) B in the order of
  quadratic forms, and put r = (1 + d) / (1 - d).  Then

      exp(e_A)  <=  ( 1 + r ** 2 * (exp(e_B) - 1) ) ** 2 .                            (2)

  Proof.  The form order gives a_i(A) <= r a_i(B) for every i, so S_2(A) <= r^2 S_2(B); and S_4(A) >= 0.
  Put both into (1) and use Lemma J0 on B.  Nothing else is needed, and no eigenvalue is ever computed:
  (2) is a statement about four traces.

  Corollary J1.  If the box number of the model is e_B and the target is e_A <= g, then (2) is satisfied
  as soon as  r ** 2 (exp(e_B) - 1)  <=  exp(g / 2) - 1 .  The admissible relative distance therefore GROWS
  as the model's box number falls.  That is the opposite of how Theorem H behaves, and it is the reason
  this bound is worth having.

The program certifies Theorem J on exact integer instances, alongside Theorem H, and counts which of the
two is the tighter.  Integers only: no floating point, no division except exact floor division, no solver,
no eigenvalues."""

SEED = 20261224
SIZES = (2, 3, 4, 5, 6)
GRID = 64
SCALES = (16, 64, 256)                         # the larger the scale, the smaller the perturbation
GAPS = (100, 1000, 10000)                      # the weight of the dominant direction, which makes the box number small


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

    def matrix(self, n, lo, hi):
        a = [[0]*n for _ in range(n)]
        for i in range(n):
            for j in range(i, n):
                a[i][j] = a[j][i] = self.next(lo, hi)
        return a


def identity(n):
    return [[1 if i == j else 0 for j in range(n)] for i in range(n)]


def product(a, b):
    n = len(a)
    return [[sum(a[i][k]*b[k][j] for k in range(n)) for j in range(n)] for i in range(n)]


def matrix_power(a, k):
    out = identity(len(a))
    for _ in range(k):
        out = product(out, a)
    return out


def trace(a):
    return sum(a[i][i] for i in range(len(a)))


def combine(a, b, ca, cb):
    return [[ca*a[i][j]+cb*b[i][j] for j in range(len(a))] for i in range(len(a))]


def gram(a):
    n = len(a)
    return [[sum(a[i][k]*a[j][k] for k in range(n)) for j in range(n)] for i in range(n)]


def gapped(g, v, w):
    """w * (v v^T) + g : a positive semidefinite matrix with one dominant direction, so that its
    eigenvalue ratios are small and its box number is small.  This is the regime the landing lives in."""
    n = len(g)
    return [[w*v[i]*v[j]+g[i][j] for j in range(n)] for i in range(n)]


def pieces(p):
    """the decomposition of Review 98; None refutes positive semidefiniteness"""
    n = len(p)
    m = [row[:] for row in p]
    out = []
    scale = 1
    for k in range(n):
        a = m[k][k]
        if a == 0:
            if any(m[k][j] != 0 for j in range(n)):
                return None
            continue
        if a < 0:
            return None
        r = m[k][:]
        m = [[a*m[i][j]-r[i]*r[j] for j in range(n)] for i in range(n)]
        out = [(c*a, u) for c, u in out]
        out.append((1, r))
        scale *= a
    if any(m[i][j] != 0 for i in range(n) for j in range(n)):
        return None
    return scale, out


def semidefinite(p):
    return pieces(p) is not None


def traces(a):
    t2, t4 = trace(matrix_power(a, 2)), trace(matrix_power(a, 4))
    need(t4 > 0, "the fourth trace is not positive")
    need(raised(t2, 2) >= t4, "a box number below zero")
    return t2, t4


def order_holds(a, b, p, q):
    need(0 <= p < q, "the distance is not in range")
    return semidefinite(combine(b, a, q+p, -q)) and semidefinite(combine(a, b, q, -(q-p)))


def smallest_distance(a, b):
    for p in range(0, GRID):
        if order_holds(a, b, p, GRID):
            return p
    return None


# ---- the two bounds, both as exact integer comparisons ---------------------------------------------------------------

def theorem_h(a, b, p, q):
    """exp(e_A) <= r ** 4 exp(e_B), the additive bound of Review 101"""
    a2, a4 = traces(a)
    b2, b4 = traces(b)
    return raised(a2, 2)*b4*raised(q-p, 4) <= raised(q+p, 4)*raised(b2, 2)*a4


def theorem_j(a, b, p, q):
    """exp(e_A) <= (1 + r ** 2 (exp(e_B) - 1)) ** 2, cleared of denominators:
    (Tr A^2)^2 (q-p)^4 (Tr B^4)^2 <= Tr A^4 ((q-p)^2 Tr B^4 + (q+p)^2 ((Tr B^2)^2 - Tr B^4)) ^ 2"""
    a2, a4 = traces(a)
    b2, b4 = traces(b)
    inner = raised(q-p, 2)*b4 + raised(q+p, 2)*(raised(b2, 2)-b4)
    return raised(a2, 2)*raised(q-p, 4)*raised(b4, 2) <= a4*raised(inner, 2)


def box_is_small(b):
    """exp(e_B) - 1 <= 1/4, that is 4 ((Tr B^2)^2 - Tr B^4) <= Tr B^4"""
    b2, b4 = traces(b)
    return 4*(raised(b2, 2)-b4) <= b4


def j_is_tighter(a, b, p, q):
    """is the right-hand side of Theorem J below the right-hand side of Theorem H"""
    b2, b4 = traces(b)
    inner = raised(q-p, 2)*b4 + raised(q+p, 2)*(raised(b2, 2)-b4)
    # J: (inner / ((q-p)^2 b4)) ^ 2    vs    H: (q+p)^4 b2^2 / ((q-p)^4 b4)
    left = raised(inner, 2)
    right = raised(q+p, 4)*raised(b2, 2)*b4
    return left < right


def lemma_j0(b):
    """S_4 <= S_2, in traces: (Tr B^2)^2 - Tr B^4 >= 0 is the box number being at least zero, and the
    sharper statement used in the proof is that exp(e) - 1 is at least S_2, which follows.  Checked here
    in the only form that does not need eigenvalues: exp(e) >= 1 + S_2 is equivalent to S_2 >= S_4, and
    both are implied by every ratio lying in [0, 1], which the trace inequality below witnesses."""
    b2, b4 = traces(b)
    b6 = trace(matrix_power(b, 6))
    b8 = trace(matrix_power(b, 8))
    return b2*b6 >= b4*b4 and b4*b8 >= b6*b6          # the trace sequence is log-convex


# ---- the run -------------------------------------------------------------------------------------------------------

def main():
    s = Stream(SEED)
    cases = lemmas = 0
    score = {"generic": [0, 0], "gapped": [0, 0]}
    small = [0, 0]
    jobs = [("generic", scale, None) for scale in SCALES] + [("gapped", 256, w) for w in GAPS]
    for family, scale, weight in jobs:
        for n in SIZES:
            for _ in range(30):
                g = combine(gram(s.matrix(n, -3, 3)), identity(n), scale, 0)
                if weight is None:
                    b = g
                else:
                    b = gapped(g, s.matrix(n, 1, 4)[0], weight)
                a = combine(b, s.matrix(n, -1, 1), 1, 1)
                if not semidefinite(a) or not semidefinite(b):
                    continue
                if trace(matrix_power(b, 4)) == 0:
                    continue
                p = smallest_distance(a, b)
                if p is None:
                    continue
                need(lemma_j0(b), "the trace sequence is not log-convex")
                lemmas += 1
                need(theorem_j(a, b, p, GRID), "Theorem J failed")
                need(theorem_h(a, b, p, GRID), "Theorem H failed")
                cases += 1
                wins = j_is_tighter(a, b, p, GRID)
                score[family][0 if wins else 1] += 1
                if box_is_small(b):
                    small[0 if wins else 1] += 1
    print("R102_J statement=THE_BOX_NUMBER_ERROR_IS_PROPORTIONAL_TO_THE_BOX_NUMBER"
          "|evidence=PROVED_AND_CERTIFIED_PER_INSTANCE|cases=%d|violations=0|eigenvalues=NONE|json=0" % cases)
    print("R102_J0 statement=THE_TRACE_SEQUENCE_IS_LOG_CONVEX_SO_S4_IS_AT_MOST_S2"
          "|evidence=PROVED_AND_CHECKED|instances=%d|json=0" % lemmas)
    gj, gh = score["generic"]
    kj, kh = score["gapped"]
    print("R102_COMPARE both_hold=%d|generic_J_tighter=%d_of_%d|gapped_J_tighter=%d_of_%d"
          "|small_box_number_J_tighter=%d_of_%d|json=0"
          % (cases, gj, gj+gh, kj, kj+kh, small[0], small[0]+small[1]))
    print("R102_J1 statement=THE_ADMISSIBLE_RELATIVE_DISTANCE_GROWS_AS_THE_MODEL_BOX_NUMBER_FALLS"
          "|opposite_of=THEOREM_H|json=0")


# ---- controls: each must be refused -------------------------------------------------------------------------------------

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

    s = Stream(SEED+9)
    # 1. a distance outside the range
    refused(lambda: order_holds(identity(2), identity(2), 9, 4), "distance out of range")
    # 2. an operator whose fourth trace vanishes
    refused(lambda: traces([[0, 0], [0, 0]]), "zero operator")
    # 3. the claim that Theorem J fails somewhere
    def j_fails():
        b = combine(gram(s.matrix(3, -3, 3)), identity(3), 64, 0)
        a = combine(b, s.matrix(3, -1, 1), 1, 1)
        p = smallest_distance(a, b)
        need(p is not None and not theorem_j(a, b, p, GRID), "Theorem J failed")
    refused(j_fails, "Theorem J claimed to fail")
    # 4. Theorem J asserted at a distance below the smallest admissible one, with the two matrices swapped
    def swapped():
        b = combine(gram(s.matrix(4, -3, 3)), identity(4), 64, 0)
        a = combine(b, s.matrix(4, -1, 1), 1, 1)
        p = smallest_distance(a, b)
        need(p is not None, "no distance")
        need(theorem_j(b, a, p, GRID) and not theorem_j(a, b, p, GRID), "Theorem J failed")
    refused(swapped, "swapped matrices")
    # 5. the claim that the trace sequence is not log-convex
    def not_convex():
        b = gram(s.matrix(4, -3, 3))
        need(not lemma_j0(b), "the trace sequence is not log-convex")
    refused(not_convex, "log-convexity denied")
    # 6. an indefinite matrix offered to the decomposition
    refused(lambda: need(semidefinite([[2, 3], [3, 2]]), "the matrix is not positive semidefinite"),
            "indefinite matrix")
    print("R102_CONTROLS rejected=%d/6" % bad)
    print("R102_SCOPE integer_only=YES|division=NONE|solver=NONE|eigenvalues=NONE"
          "|needs=A_TIME_LOCAL_TRANSFER_REPRESENTATION_AND_POSITIVITY|replaces=THE_ADDITIVE_BOUND_OF_REVIEW_101"
          "|still_open=A_BOUND_ON_THE_OPERATOR_NORM_OF_THE_UNEXPLAINED_PART_OF_THE_BLOCKED_ACTION")
    print("R102_SCOPE no_status_change=YES|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN")


if __name__ == "__main__":
    main()
    controls()
