#!/usr/bin/env python3
"""Review 98: the three laws that Review 96 could only check on instances, now certified.

Review 96 certified three of its six matrix laws per instance and left three checked only: the power-sum
law M3, the Holder step M4 and the trace convexity law M5. This program closes all three.

  L1, the trace convexity law M5.  PROVED, not merely certified, for an even first exponent:

      sum of the squares of the entries of  X = T^m C T^(p-m) - T^(p-m) C T^m
          =  2 Tr(C T^(2m) C T^(2p-2m))  -  2 Tr(C T^p C T^p) .

  The left side is a sum of squares, so the right side is non-negative.  The identity uses nothing but the
  cyclic property of the trace and the symmetry of C and T; in particular T need NOT be positive
  semidefinite, which is weaker than the hypothesis Review 96 assumed.  The program checks the identity
  exactly on instances; the identity itself is the proof.

  L2, the power-sum law M3, Tr(A^q) <= (Tr A)^q for A positive semidefinite.  CERTIFIED PER INSTANCE.
  Written proof: A <= (Tr A) I, so Tr(A^(j-1)(Tr A I - A)) >= 0 for every j, which gives
  Tr(A^j) <= Tr A * Tr(A^(j-1)); chaining from j = q down to 1 gives the law.  Each step needs only that
  the trace of a product of two positive semidefinite matrices is non-negative, and that is certified here
  by an exact integer decomposition  N P = sum_k c_k u_k u_k^T  with N and every c_k positive.

  L3, the Holder step M4, (sum x^(2q))(sum x)^(2q-2) >= (sum x^2)^(2q-1) for x >= 0.  CERTIFIED.
  Written proof: it is the inequality of Jensen for the convex function u -> u^r with r = 2q-1 and the
  weights x_i themselves.  The convexity is certified once and for all by a positive-coefficient identity,

      u^r - m^r - r m^(r-1) (u - m)  =  (u - m)^2 p_r(u, m) ,   every coefficient of p_r positive,

  and the weighted sum of that identity is itself an exact integer identity,

      W (W^(r-1) sum x^(r+1) - N^r)  =  sum_i x_i (W x_i - N)^2 p_r(W x_i, N) ,   W = sum x,  N = sum x^2 ,

  whose right side is manifestly non-negative for x >= 0.

Integers only: no floating point, no division except exact floor division, no solver.  Nothing here is
about Yang-Mills; these are the matrix and scalar steps that the notes of Reviews 82, 89 and 93 use."""

SEED = 20261224
SIZES = (2, 3, 4, 5, 6)
EXPONENTS = (3, 5, 7, 9, 11)                   # r = 2q-1 for q = 2, 3, 4, 5, 6
WIDTHS = (1, 2, 3, 4, 5, 6, 7, 8)                    # number of variables in the Holder step


def need(ok, label):
    if not ok:
        raise ArithmeticError(label)


def raised(x, n):
    """integer power by repeated squaring; only multiplication is used"""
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
    """a plain integer generator, so the instances are the same on every machine"""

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

    def vector(self, n, lo, hi):
        return [self.next(lo, hi) for _ in range(n)]


# ---- integer matrices ------------------------------------------------------------------------------------------------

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


def difference(a, b):
    return [[a[i][j]-b[i][j] for j in range(len(a))] for i in range(len(a))]


def times(a, c):
    return [[c*a[i][j] for j in range(len(a))] for i in range(len(a))]


def squares(a):
    return sum(a[i][j]*a[i][j] for i in range(len(a)) for j in range(len(a)))


def form(q, u):
    """u^T Q u, an integer"""
    n = len(u)
    return sum(u[i]*q[i][j]*u[j] for i in range(n) for j in range(n))


def gram_of_squares(a):
    """A A^T, positive semidefinite by construction, used to build instances"""
    n = len(a)
    return [[sum(a[i][k]*a[j][k] for k in range(n)) for j in range(n)] for i in range(n)]


# ---- the decomposition that certifies a positive semidefinite matrix ---------------------------------------------------

def pieces(p):
    """N P = sum_k c_k u_k u_k^T with N and every c_k a positive integer and every u_k an integer vector.
    Returns (N, [(c, u), ...]) when P is positive semidefinite, and None when the elimination meets a
    negative pivot or a zero pivot on a row that is not zero, both of which refute semidefiniteness."""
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


def trace_of_product_is_not_negative(p, q):
    """certifies Tr(P Q) >= 0 for positive semidefinite integer P and Q, by the decomposition of P:
    N Tr(P Q) = sum_k c_k u_k^T Q u_k, every term of which is checked to be non-negative"""
    d = pieces(p)
    need(d is not None, "the first matrix is not positive semidefinite")
    scale, out = d
    total = 0
    for c, u in out:
        value = form(q, u)
        need(value >= 0, "a quadratic form came out negative")
        total += c*value
    need(total == scale*trace(product(p, q)), "the decomposition does not reproduce the trace")
    return total, scale, len(out)


# ---- L1: the trace convexity law, proved by a sum of squares -----------------------------------------------------------

def convexity_identity(c, t, p, m):
    """sum of the squares of the entries of T^m C T^(p-m) - T^(p-m) C T^m
       == 2 Tr(C T^(2m) C T^(2p-2m)) - 2 Tr(C T^p C T^p).
    Returns the two sides."""
    need(0 <= m <= p, "exponent out of range")
    lo, hi = matrix_power(t, m), matrix_power(t, p-m)
    x = difference(product(product(lo, c), hi), product(product(hi, c), lo))
    left = squares(x)
    g, rest = 2*m, 2*p-2*m
    far = trace(product(product(c, matrix_power(t, g)), product(c, matrix_power(t, rest))))
    near = trace(product(product(c, matrix_power(t, p)), product(c, matrix_power(t, p))))
    return left, 2*(far-near), far, near


# ---- L2: the power-sum law, certified per instance ---------------------------------------------------------------------

def power_sum_chain(a, q):
    """Tr(A^q) <= (Tr A)^q for A positive semidefinite, by the chain Tr(A^j) <= Tr A * Tr(A^(j-1)).
    Returns the number of steps certified."""
    n = len(a)
    need(pieces(a) is not None, "A is not positive semidefinite")
    t = trace(a)
    need(t >= 0, "a positive semidefinite matrix with a negative trace")
    gap = difference(times(identity(n), t), a)
    need(pieces(gap) is not None, "Tr A times the identity does not dominate A")
    steps = 0
    for j in range(2, q+1):
        below = matrix_power(a, j-1)
        trace_of_product_is_not_negative(below, gap)
        need(trace(matrix_power(a, j)) <= t*trace(below), "a step of the chain failed")
        steps += 1
    need(trace(matrix_power(a, q)) <= raised(t, q), "the power-sum law failed")
    return steps


# ---- L3: the Holder step, certified by a positive-coefficient identity ---------------------------------------------------

def binomial(n, k):
    if k < 0 or k > n:
        return 0
    out = 1
    for i in range(k):
        out = out*(n-i)//(i+1)
    return out


def tangent_polynomial(r):
    """p_r(u, m) with u^r - m^r - r m^(r-1) (u - m) = (u - m)^2 p_r(u, m).
    Returned as a dictionary from (power of u, power of m) to an integer coefficient."""
    need(r >= 2, "exponent too small")
    shifted = {}                                   # u = m + s, so the left side in (s, m)
    for k in range(r+1):
        shifted[(k, r-k)] = shifted.get((k, r-k), 0) + binomial(r, k)
    shifted[(0, r)] = shifted.get((0, r), 0) - 1
    shifted[(1, r-1)] = shifted.get((1, r-1), 0) - r
    shifted = {k: v for k, v in shifted.items() if v}
    need(all(k[0] >= 2 for k in shifted), "the left side is not divisible by the square")
    quotient = {(k[0]-2, k[1]): v for k, v in shifted.items()}
    out = {}                                       # back to (u, m) with s = u - m
    for (i, j), v in quotient.items():
        for e in range(i+1):
            sign = 1 if (i-e) % 2 == 0 else -1
            key = (e, j+i-e)
            out[key] = out.get(key, 0) + v*binomial(i, e)*sign
    return {k: v for k, v in out.items() if v}


def evaluate(poly, u, m):
    return sum(c*raised(u, i)*raised(m, j) for (i, j), c in poly.items())


def tangent_is_positive(r):
    """the certificate of convexity: every coefficient of p_r is positive, and the identity holds"""
    poly = tangent_polynomial(r)
    need(poly and min(poly.values()) > 0, "a coefficient of the quotient is not positive")
    need(all(i+j == r-2 for (i, j) in poly), "the quotient is not homogeneous of the right degree")
    for u in range(0, 7):
        for m in range(0, 7):
            left = raised(u, r)-raised(m, r)-r*raised(m, r-1)*(u-m)
            need(left == (u-m)*(u-m)*evaluate(poly, u, m), "the tangent identity failed")
    return min(poly.values()), len(poly)


def holder_identity(x, r, poly):
    """W (W^(r-1) sum x^(r+1) - N^r) == sum_i x_i (W x_i - N)^2 p_r(W x_i, N),  W = sum x, N = sum x^2.
    Returns the two sides and the value of the law itself."""
    need(all(v >= 0 for v in x), "a negative weight")
    w = sum(x)
    n = sum(v*v for v in x)
    law = raised(w, r-1)*sum(raised(v, r+1) for v in x)-raised(n, r)
    left = w*law
    right = 0
    for v in x:
        term = v*(w*v-n)*(w*v-n)*evaluate(poly, w*v, n)
        need(term >= 0, "a term of the sum came out negative")
        right += term
    return left, right, law


# ---- the run -------------------------------------------------------------------------------------------------------------

def main():
    s = Stream(SEED)

    done = 0
    for n in SIZES:
        for p in range(1, 6):
            for m in range(0, p+1):
                for _ in range(10):
                    c = s.matrix(n, -4, 4)
                    t = s.matrix(n, -4, 4)
                    left, right, far, near = convexity_identity(c, t, p, m)
                    need(left == right, "the sum-of-squares identity failed")
                    need(far >= near, "the convexity law failed")
                    done += 1
    print("R98_L1 law=M5_TRACE_CONVEXITY|was=CHECKED_ON_INSTANCES|now=PROVED"
          "|evidence=SUM_OF_SQUARES_IDENTITY|first_exponent=EVEN_ONLY"
          "|positive_semidefiniteness_of_T=NOT_NEEDED|instances=%d|violations=0|json=0" % done)

    chain = steps = 0
    for n in SIZES:
        for q in (2, 3, 4, 5, 6):
            for _ in range(8):
                a = gram_of_squares(s.matrix(n, -3, 3))
                steps += power_sum_chain(a, q)
                chain += 1
    print("R98_L2 law=M3_POWER_SUMS|was=CHECKED_ON_INSTANCES|now=CERTIFIED_PER_INSTANCE"
          "|evidence=INTEGER_POSITIVE_SEMIDEFINITE_DECOMPOSITION|instances=%d|chain_steps=%d"
          "|violations=0|json=0" % (chain, steps))

    smallest = []
    for r in EXPONENTS:
        lo, terms = tangent_is_positive(r)
        smallest.append((r, lo, terms))
    cases = 0
    for r in EXPONENTS:
        poly = tangent_polynomial(r)
        for width in WIDTHS:
            for _ in range(10):
                x = s.vector(width, 0, 9)
                left, right, law = holder_identity(x, r, poly)
                need(left == right, "the weighted identity failed")
                need(law >= 0, "the Holder step failed")
                cases += 1
    print("R98_L3 law=M4_HOLDER|was=CHECKED_ON_INSTANCES|now=CERTIFIED"
          "|evidence=TANGENT_LINE_POSITIVE_COEFFICIENT_IDENTITY|exponents=%s"
          "|smallest_coefficient=%d|instances=%d|violations=0|json=0"
          % (",".join(str(r) for r, _, _ in smallest), min(lo for _, lo, _ in smallest), cases))

    print("R98_TOOL name=INTEGER_POSITIVE_SEMIDEFINITE_DECOMPOSITION"
          "|statement=N_TIMES_P_IS_A_POSITIVE_COMBINATION_OF_RANK_ONE_INTEGER_PIECES"
          "|used_by=L2|division=NONE|solver=NONE|json=0")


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

    s = Stream(SEED+1)
    # 1. a matrix that is not positive semidefinite is refused by the decomposition
    refused(lambda: power_sum_chain([[1, 2], [2, 1]], 3), "indefinite matrix")
    # 2. the trace of a product with a matrix that is not positive semidefinite
    refused(lambda: trace_of_product_is_not_negative(gram_of_squares(s.matrix(3, -3, 3)), [[-1, 0, 0], [0, 1, 0], [0, 0, 1]]),
            "second matrix not positive semidefinite")
    # 3. a negative weight in the Holder step
    refused(lambda: holder_identity([3, -1, 2], 3, tangent_polynomial(3)), "negative weight")
    # 4. the tangent identity at an exponent below two
    refused(lambda: tangent_is_positive(1), "exponent below two")
    # 5. an exponent outside the range of the convexity identity
    refused(lambda: convexity_identity(identity(2), identity(2), 2, 3), "exponent out of range")
    # 6. the decomposition asked to reproduce the trace of the wrong product
    def wrong_trace():
        a = gram_of_squares(s.matrix(3, -3, 3))
        b = gram_of_squares(s.matrix(3, -3, 3))
        d = pieces(a)
        scale, out = d
        total = sum(c*form(b, u) for c, u in out)
        need(total == scale*trace(product(b, b)), "the decomposition does not reproduce the trace")
    refused(wrong_trace, "wrong product")
    # 7. a semidefinite matrix with a zero pivot on a row that is not zero
    refused(lambda: power_sum_chain([[0, 1], [1, 0]], 2), "zero pivot on a row that is not zero")
    print("R98_CONTROLS rejected=%d/7" % bad)
    print("R98_SCOPE integer_only=YES|division=NONE|solver=NONE|floating_point=NONE"
          "|three_laws_of_R96_closed=M3,M4,M5|M5_even_first_exponent_only=YES"
          "|not_covered=R89_THEOREM_B_AS_A_WHOLE,R85,R88,R90,R91,R93_ESTIMATES,R94_THEOREM_D,R97_MEASUREMENT")
    print("R98_SCOPE no_status_change=YES|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN")


if __name__ == "__main__":
    main()
    controls()
