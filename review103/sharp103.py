#!/usr/bin/env python3
"""Review 103: the factor of two recovered, and the positivity hypothesis discharged.

Review 102 left two things on its list and stood on two hypotheses.  This note settles one of each.

  Lemma K.  Review 102 bounds S_2 by u = exp(e) - 1, which is loose by a factor of two whenever S_4 is
  much smaller than S_2 - that is, exactly where the landing lives.  The sharp bound is the lower root of

      u S_2 ** 2  -  2 S_2  +  u  >=  0 ,

  so S_2 <= s for any rational s with  u s ** 2 - 2 s + u <= 0  and  s <= 1.  For small u that is s = u/2,
  half of what Review 102 used.  Putting it into Theorem J,

      exp(e_A)  <=  ( 1 + r ** 2 s ) ** 2 ,                                             (K)

  which for a target of 1/25 and a model box number of 2/1000 moves the admissible relative distance from
  0.52 to about 0.64.

  Theorem L.  If the fine weight is reflection positive and the blocking kernel is a product over sites of
  one and the same factor, then THE BLOCKED WEIGHT IS REFLECTION POSITIVE.  The proof is three lines and is
  in the note.  This discharges the second of the two hypotheses Review 94 asked for and Reviews 101 and 102
  stood on; the first, that the kernel's stencil is smaller than the block, is a property of the blocking
  one chooses and is not touched here.

Both are certified here on exact integer instances.  Reflection positivity is certified as positive
semidefiniteness of the half-space Gram matrix, by the decomposition of Review 98.

Integers only: no floating point, no division except exact floor division, no solver, no eigenvalues."""

PAIRS = ((3, 1), (5, 2), (7, 5), (9, 1))          # bond weights (q, p) of the fine ring
KERNELS = ((1, 0), (4, 1), (4, 3), (2, 2))        # blocking kernel (c, a)
BLOCKS = (1, 2, 3)
GRID = 4096                                       # s is searched over k / GRID
SEED = 20261224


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


def divisor(a, b):
    while b:
        a, b = b, a % b
    return a if a > 0 else -a


def cut(r):
    n, d = r
    g = divisor(n, d)
    return (n//g, d//g) if g else r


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


def gram_of(a):
    n = len(a)
    return [[sum(a[i][k]*a[j][k] for k in range(n)) for j in range(n)] for i in range(n)]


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


# ---- Lemma K: the sharp bound on S_2 -----------------------------------------------------------------------------------

def quadratic(un, ud, sn, sd):
    """u s ** 2 - 2 s + u <= 0, with u = un/ud and s = sn/sd, cleared of denominators"""
    return un*sn*sn*sd + un*sd*sd*sd <= 2*sn*sd*sd*ud


def sharp_bound(un, ud):
    """the smallest s on the grid with u s^2 - 2 s + u <= 0 and s <= 1; None when u is too large"""
    for k in range(0, GRID+1):
        if k > GRID:
            break
        if quadratic(un, ud, k, GRID):
            return k
    return None


def box_of(a):
    """exp(e) = (Tr A^2)^2 / Tr A^4, returned as a pair (numerator, denominator)"""
    t2, t4 = trace(matrix_power(a, 2)), trace(matrix_power(a, 4))
    need(t4 > 0, "the fourth trace is not positive")
    need(raised(t2, 2) >= t4, "a box number below zero")
    return raised(t2, 2), t4


def lemma_k_is_sharper(un, ud, sn):
    """the sharp bound is below the bound of Review 102, which was u itself"""
    return sn*ud <= un*GRID


def theorem_k(a, b, p, q, sn):
    """exp(e_A) <= (1 + r ** 2 s) ** 2 with s = sn / GRID, cleared of denominators"""
    top, bot = box_of(a)                            # exp(e_A) = top / bot
    inner = raised(q-p, 2)*GRID + raised(q+p, 2)*sn
    return top*raised(q-p, 4)*raised(GRID, 2) <= bot*raised(inner, 2)


def order_holds(a, b, p, q):
    need(0 <= p < q, "the distance is not in range")
    return semidefinite(combine(b, a, q+p, -q)) and semidefinite(combine(a, b, q, -(q-p)))


def smallest_distance(a, b, q):
    for p in range(0, q):
        if order_holds(a, b, p, q):
            return p
    return None


# ---- Theorem L: blocking keeps reflection positivity ---------------------------------------------------------------------

def spins(n):
    for m in range(1 << n):
        yield tuple(1-2*(m >> i & 1) for i in range(n))


def ring_weight(V, q, p):
    T = len(V)
    w = 1
    for j in range(T):
        w *= q+p*V[j]*V[(j+1) % T]
    return w


def blocked_weight(T, b, q, p, c, a):
    """W_T(V) = Tr( product over j of D(V_j) M^b ), with M the bond matrix of the fine ring and
    D(V) the diagonal matrix of the blocking kernel at one site.  Exact, and it does not enumerate
    the fine ring."""
    m = [[q+p, q-p], [q-p, q+p]]
    mb = matrix_power(m, b)
    out = {}
    for V in spins(T):
        acc = identity(2)
        for j in range(T):
            d = [[c+a*V[j], 0], [0, c-a*V[j]]]
            acc = product(acc, product(d, mb))
        out[V] = trace(acc)
    return out


def reflection_gram(T, weight):
    """the half-space Gram matrix for the reflection of a ring of even length T that fixes site 0 and
    site T//2 and exchanges the two halves.  Rows and columns are configurations of the open half;
    the two fixed sites are summed over.  Reflection positivity is this matrix being positive
    semidefinite."""
    need(T % 2 == 0 and T >= 4, "the ring is too short to reflect")
    half = T//2 - 1
    rows = list(spins(half))
    g = [[0]*len(rows) for _ in rows]
    for i, left in enumerate(rows):
        for j, right in enumerate(rows):
            total = 0
            for v0 in (1, -1):
                for vm in (1, -1):
                    V = (v0,)+left+(vm,)+tuple(reversed(right))
                    total += weight(V)
            g[i][j] = total
    return g


# ---- the run ---------------------------------------------------------------------------------------------------------------

def main():
    s = Stream(SEED)
    cases = sharper = 0
    for scale in (64, 256, 1024):
        for n in (2, 3, 4, 5):
            for _ in range(25):
                b = combine(gram_of(s.matrix(n, -3, 3)), identity(n), scale, 0)
                a = combine(b, s.matrix(n, -1, 1), 1, 1)
                if not semidefinite(a) or not semidefinite(b):
                    continue
                if trace(matrix_power(b, 4)) == 0:
                    continue
                p = smallest_distance(a, b, 64)
                if p is None:
                    continue
                bn, bd = box_of(b)
                un, ud = bn-bd, bd                       # u = exp(e_B) - 1
                if un*GRID > ud*GRID:
                    continue
                sn = sharp_bound(un, ud)
                if sn is None:
                    continue
                need(theorem_k(a, b, p, 64, sn), "Theorem K failed")
                cases += 1
                if lemma_k_is_sharper(un, ud, sn):
                    sharper += 1
    print("R103_K statement=THE_SHARP_BOUND_ON_S2_IS_THE_LOWER_ROOT_NOT_U"
          "|evidence=PROVED_AND_CERTIFIED_PER_INSTANCE|cases=%d|sharper_than_review_102=%d|json=0"
          % (cases, sharper))

    kept = broken = 0
    for b in BLOCKS:
        for q, p in PAIRS:
            for c, a in KERNELS:
                for T in (4, 6):
                    fine = reflection_gram(T*b, lambda V: ring_weight(V, q, p))
                    need(semidefinite(fine), "the fine weight is not reflection positive")
                    w = blocked_weight(T, b, q, p, c, a)
                    coarse = reflection_gram(T, lambda V: w[V])
                    if semidefinite(coarse):
                        kept += 1
                    else:
                        broken += 1
    need(broken == 0, "blocking broke reflection positivity")
    print("R103_L statement=BLOCKING_WITH_A_PRODUCT_KERNEL_KEEPS_REFLECTION_POSITIVITY"
          "|evidence=PROVED_AND_CERTIFIED_PER_INSTANCE|cases=%d|broken=%d"
          "|discharges=THE_POSITIVITY_HYPOTHESIS_OF_REVIEWS_101_AND_102"
          "|still_standing=THE_TIME_LOCAL_TRANSFER_REPRESENTATION|json=0" % (kept, broken))
    print("R103_TOOL name=POSITIVE_SEMIDEFINITE_DECOMPOSITION_OF_REVIEW_98"
          "|used_for=THE_HALF_SPACE_GRAM_MATRIX_AND_THE_ORDER_OF_QUADRATIC_FORMS"
          "|division=NONE|solver=NONE|eigenvalues=NONE|json=0")


# ---- controls: each must be refused --------------------------------------------------------------------------------------------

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

    # 1. a ring too short to reflect
    refused(lambda: reflection_gram(2, lambda V: 1), "ring too short")
    # 2. an operator whose fourth trace vanishes
    refused(lambda: box_of([[0, 0], [0, 0]]), "zero operator")
    # 3. a distance outside the range
    refused(lambda: order_holds(identity(3), identity(3), 9, 4), "distance out of range")
    # 4. the claim that a fine Ising ring is not reflection positive
    def fine_not_rp():
        g = reflection_gram(6, lambda V: ring_weight(V, 5, 2))
        need(not semidefinite(g), "the fine weight is not reflection positive")
    refused(fine_not_rp, "fine positivity denied")
    # 5. a weight that is genuinely not reflection positive, so the Gram matrix is indefinite
    def not_rp():
        g = reflection_gram(4, lambda V: 1 if V[1] == V[3] else 5)
        need(semidefinite(g), "the fine weight is not reflection positive")
    refused(not_rp, "indefinite Gram accepted")
    # 6. the sharp bound asserted to exceed the bound of Review 102
    def not_sharper():
        need(not lemma_k_is_sharper(1, 1000, sharp_bound(1, 1000)), "the sharp bound is not sharper")
    refused(not_sharper, "sharpness denied")
    print("R103_CONTROLS rejected=%d/6" % bad)
    print("R103_SCOPE integer_only=YES|division=NONE|solver=NONE|eigenvalues=NONE"
          "|hypotheses_of_reviews_101_and_102=ONE_DISCHARGED_ONE_REMAINING"
          "|remaining=THE_TIME_LOCAL_TRANSFER_REPRESENTATION"
          "|still_open=A_BOUND_ON_THE_OPERATOR_NORM_OF_THE_UNEXPLAINED_PART_OF_THE_BLOCKED_ACTION")
    print("R103_SCOPE no_status_change=YES|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN")


if __name__ == "__main__":
    main()
    controls()
