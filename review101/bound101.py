#!/usr/bin/env python3
"""Review 101: the box-number error of a model, bounded by its relative operator distance.

Review 100 left one question, sharply posed: how far can the box number of a fitted local model be from
the box number of the weight it was fitted to?  In the transfer-matrix language the question has an
answer, and the answer carries no factor of the volume.

Let the coarse weight be time-local, so that the partition function on the torus with T slices is the
trace of the T-th power of a positive operator.  Write A for the true transfer operator and B for the
model's.  The box number of each is then a ratio of traces,

    exp(e_A) = (Tr A^2)^2 / Tr A^4 ,          exp(e_B) = (Tr B^2)^2 / Tr B^4 ,

because the overall normalisation of the operator cancels: replacing A by cA leaves the ratio alone.
That cancellation IS the cancellation of the bulk, and it is exact, with no expansion and no estimate.

  Theorem H.  Let A and B be positive semidefinite with

      (1 - d) B  <=  A  <=  (1 + d) B          in the order of quadratic forms, 0 <= d < 1.

  Then for every n >= 1,  (1 - d)^n Tr B^n <= Tr A^n <= (1 + d)^n Tr B^n, and with r = (1+d)/(1-d),

      r^(-4) exp(e_B)  <=  exp(e_A)  <=  r^4 exp(e_B) .

  Corollary H1.  |e_A - e_B| <= 4 log r, which is at most 8 d / (1 - d).  The bound does not grow with
  the size of the operator, that is, with the volume of a time slice: a relative error of d costs about
  8 d in the box number however large the lattice is.

  Corollary H2.  If log A - log B has operator norm at most v then exp(-v) B <= A <= exp(v) B, so
  Theorem H applies with d = exp(v) - 1.

So the open question of Review 100 becomes one local question: how large is the operator norm, on a single
time slice, of the part of the blocked action that the fit does not explain.  That is a quantity with a
definite meaning, and it replaces an error that nothing bounded at all.

This program certifies Theorem H on exact integer instances.  The order of quadratic forms is certified by
the decomposition of Review 98: an integer matrix is positive semidefinite exactly when the elimination
below runs to the end with no negative pivot, and the decomposition it produces is the certificate.

Integers only: no floating point, no division except exact floor division, no solver, no eigenvalues."""

SEED = 20261224
SIZES = (2, 3, 4, 5, 6)
GRID = 64                                      # d is searched over p / GRID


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
    """ca * a + cb * b, integer"""
    return [[ca*a[i][j]+cb*b[i][j] for j in range(len(a))] for i in range(len(a))]


def gram(a):
    n = len(a)
    return [[sum(a[i][k]*a[j][k] for k in range(n)) for j in range(n)] for i in range(n)]


# ---- the positive-semidefinite certificate of Review 98 -----------------------------------------------------------------

def pieces(p):
    """N P = sum_k c_k u_k u_k^T with N and every c_k a positive integer; None refutes semidefiniteness"""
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


# ---- the box number of an operator, exactly ------------------------------------------------------------------------------

def box(a):
    """exp of the box number, (Tr A^2)^2 / Tr A^4, as a pair (numerator, denominator)"""
    t2, t4 = trace(matrix_power(a, 2)), trace(matrix_power(a, 4))
    need(t4 > 0, "the fourth trace is not positive")
    return raised(t2, 2), t4


def at_least_one(a):
    """exp(e) >= 1 for every symmetric A: (Tr A^2)^2 >= Tr A^4, which is Cauchy-Schwarz on the squares
    of the eigenvalues, and is the operator form of the purity step of Review 82"""
    n, d = box(a)
    return n >= d


# ---- Theorem H ------------------------------------------------------------------------------------------------------------

def order_holds(a, b, p, q):
    """(1 - p/q) B <= A <= (1 + p/q) B, cleared of denominators"""
    need(0 <= p < q, "the distance is not in range")
    upper = combine(b, a, q+p, -q)            # (q + p) B - q A
    lower = combine(a, b, q, -(q-p))          # q A - (q - p) B
    return semidefinite(upper) and semidefinite(lower)


def smallest_distance(a, b):
    """the smallest p on the grid with (1 - p/q) B <= A <= (1 + p/q) B, or None"""
    for p in range(0, GRID):
        if order_holds(a, b, p, GRID):
            return p
    return None


def trace_bounds(a, b, p, q, n):
    """(q - p)^n Tr B^n <= q^n Tr A^n <= (q + p)^n Tr B^n"""
    ta, tb = trace(matrix_power(a, n)), trace(matrix_power(b, n))
    return (raised(q-p, n)*tb <= raised(q, n)*ta <= raised(q+p, n)*tb)


def theorem_h(a, b, p, q):
    """r^(-4) exp(e_B) <= exp(e_A) <= r^4 exp(e_B), with r = (q + p) / (q - p), cross multiplied"""
    an, ad = box(a)
    bn, bd = box(b)
    up = an*bd*raised(q-p, 4) <= raised(q+p, 4)*bn*ad
    down = an*bd*raised(q+p, 4) >= raised(q-p, 4)*bn*ad
    return up, down


# ---- the run ---------------------------------------------------------------------------------------------------------------

def main():
    s = Stream(SEED)
    cases = traces = close = 0
    worst_p = 0
    for n in SIZES:
        for _ in range(40):
            b = combine(gram(s.matrix(n, -3, 3)), identity(n), 16, 0)   # scaled, so the step below is small
            e = s.matrix(n, -1, 1)
            a = combine(b, e, 1, 1)                      # a small symmetric perturbation of B
            if not semidefinite(a) or not semidefinite(b):
                continue
            if trace(matrix_power(b, 4)) == 0:
                continue
            p = smallest_distance(a, b)
            if p is None:
                continue
            need(at_least_one(a) and at_least_one(b), "a box number below one")
            for k in (1, 2, 3, 4):
                need(trace_bounds(a, b, p, GRID, k), "a trace bound failed")
                traces += 1
            up, down = theorem_h(a, b, p, GRID)
            need(up and down, "Theorem H failed")
            cases += 1
            worst_p = max(worst_p, p)
            if 8*p <= GRID:
                close += 1
    print("R101_H statement=THE_BOX_NUMBER_ERROR_IS_BOUNDED_BY_THE_RELATIVE_OPERATOR_DISTANCE"
          "|evidence=PROVED_AND_CERTIFIED_PER_INSTANCE|cases=%d|trace_bounds=%d"
          "|largest_distance_needed=%d/%d|no_volume_factor=YES|json=0" % (cases, traces, worst_p, GRID))
    print("R101_H1 statement=THE_ERROR_IS_AT_MOST_FOUR_LOG_R_WITH_R_THE_RATIO_OF_THE_TWO_SIDES"
          "|cases_within_one_eighth=%d_of_%d|json=0" % (close, cases))
    print("R101_PURITY statement=EVERY_BOX_NUMBER_OF_A_SYMMETRIC_OPERATOR_IS_AT_LEAST_ZERO"
          "|evidence=CAUCHY_SCHWARZ_ON_THE_SQUARED_EIGENVALUES|checked_on=%d_PAIRS|json=0" % cases)
    print("R101_TOOL name=POSITIVE_SEMIDEFINITE_DECOMPOSITION_OF_REVIEW_98"
          "|used_for=THE_ORDER_OF_QUADRATIC_FORMS|division=NONE|solver=NONE|eigenvalues=NONE|json=0")


# ---- controls: each must be refused ---------------------------------------------------------------------------------------------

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

    s = Stream(SEED+5)
    # 1. a distance outside the range
    refused(lambda: order_holds(identity(2), identity(2), 7, 5), "distance out of range")
    # 2. an operator whose fourth trace vanishes
    refused(lambda: box([[0, 0], [0, 0]]), "zero operator")
    # 3. the claim that the order holds at a distance below the smallest one that works
    def too_tight():
        b = combine(gram(s.matrix(3, -3, 3)), identity(3), 16, 0)
        a = combine(b, s.matrix(3, -1, 1), 1, 1)
        p = smallest_distance(a, b)
        need(p is not None and p > 0 and order_holds(a, b, p-1, GRID), "the order held below the smallest distance")
    refused(too_tight, "order below the smallest distance")
    # 4. the claim that a trace bound holds with the two sides exchanged
    def swapped():
        b = combine(gram(s.matrix(3, -3, 3)), identity(3), 16, 0)
        a = combine(b, s.matrix(3, -1, 1), 1, 1)
        p = smallest_distance(a, b)
        need(p is not None, "no distance")
        ta, tb = trace(matrix_power(a, 2)), trace(matrix_power(b, 2))
        need(raised(GRID-p, 2)*ta <= raised(GRID, 2)*tb <= raised(GRID+p, 2)*ta
             and raised(GRID+p, 2)*tb < raised(GRID, 2)*ta, "a trace bound failed")
    refused(swapped, "exchanged trace bound")
    # 5. the claim that some symmetric operator has a box number below zero
    def below_zero():
        a = gram(s.matrix(4, -3, 3))
        need(not at_least_one(a), "a box number below one")
    refused(below_zero, "box number below zero")
    # 6. a matrix that is not positive semidefinite offered to the decomposition
    def indefinite():
        need(semidefinite([[1, 2], [2, 1]]), "the matrix is not positive semidefinite")
    refused(indefinite, "indefinite matrix")
    print("R101_CONTROLS rejected=%d/6" % bad)
    print("R101_SCOPE integer_only=YES|division=NONE|solver=NONE|eigenvalues=NONE"
          "|needs=A_TIME_LOCAL_TRANSFER_REPRESENTATION_AND_POSITIVITY"
          "|still_open=A_BOUND_ON_THE_OPERATOR_NORM_OF_THE_UNEXPLAINED_PART_OF_THE_BLOCKED_ACTION")
    print("R101_SCOPE no_status_change=YES|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN")


if __name__ == "__main__":
    main()
    controls()
