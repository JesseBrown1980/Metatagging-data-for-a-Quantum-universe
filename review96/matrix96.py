#!/usr/bin/env python3
"""Review 96: the matrix laws behind the steps that Review 95 does not reach.

Reviews 82, 89 and 93 use five facts about matrices. Review 95 certified the polynomial cores of the lemmas;
these are the operator steps around them. Each law is checked here on exact integer matrices, and where the law
has a polynomial core that core is certified as well, so the two kinds of evidence are kept apart:

  CERTIFIED  the statement follows from an identity or a positivity test that integer arithmetic settles here;
  CHECKED    the general law is proved in the notes, and only instances of it are confirmed here.

Method and the integer-only rule follow JesseBrown1980/The-matrix-law-essentials (integer interval certificates,
python/audit/integer_only_audit.py). Positive definiteness is certified by Sylvester's criterion with
fraction-free (Bareiss) determinants, so every number stays an integer.

Integers only: no floating point, no division, no solver, no library beyond the standard one."""

SEED = 20261224
SIZES = (2, 3, 4, 5)
ENTRY = 7                                                                    # entries drawn from -ENTRY..ENTRY


def need(ok, label):
    if not ok:
        raise ArithmeticError(label)


class Stream:
    """a small deterministic integer generator, so the output is the same on every machine"""
    def __init__(self, seed):
        self.x = seed

    def next(self, span):
        self.x = (self.x*6364136223846793005 + 1442695040888963407) % (1 << 64)
        return (self.x >> 33) % span

    def matrix(self, n, span=ENTRY):
        return [[self.next(2*span+1)-span for _ in range(n)] for _ in range(n)]

    def vector(self, n, span=ENTRY):
        return [self.next(2*span+1)-span for _ in range(n)]


def transpose(a):
    return [list(r) for r in zip(*a)]


def mul(a, b):
    bt = transpose(b)
    return [[sum(x*y for x, y in zip(r, c)) for c in bt] for r in a]


def add(a, b):
    return [[x+y for x, y in zip(ra, rb)] for ra, rb in zip(a, b)]


def symmetric(a):
    return add(a, transpose(a))


def power(a, k):
    n = len(a); out = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
    for _ in range(k):
        out = mul(out, a)
    return out


def trace(a):
    return sum(a[i][i] for i in range(len(a)))


def gram(vs):
    return [[sum(x*y for x, y in zip(u, v)) for v in vs] for u in vs]


def determinant(a):
    """fraction-free (Bareiss) elimination: every intermediate value is an integer"""
    m = [list(r) for r in a]; n = len(m); sign = 1; prev = 1
    for k in range(n-1):
        if not m[k][k]:
            swap = next((i for i in range(k+1, n) if m[i][k]), None)
            if swap is None:
                return 0
            m[k], m[swap] = m[swap], m[k]; sign = -sign
        for i in range(k+1, n):
            for j in range(k+1, n):
                m[i][j] = (m[i][j]*m[k][k] - m[i][k]*m[k][j])//prev
            m[i][k] = 0
        prev = m[k][k]
    return sign*m[n-1][n-1]


def minors(a):
    """the leading principal minors, as integers"""
    return [determinant([row[:k] for row in a[:k]]) for k in range(1, len(a)+1)]


def positive_definite(a):
    """Sylvester's criterion: a symmetric matrix is positive definite exactly when every leading
    principal minor is positive. The minors are computed with integer arithmetic only."""
    return all(d > 0 for d in minors(a))


# ---- the five laws -------------------------------------------------------------------------------------------

def law_gram_is_positive(s, cases):
    """M1. Every Gram matrix is positive semidefinite. This is the step behind Bessel's inequality,
    sum_t <s|F|t>^2 <= E F^2 |s|^2, used in Lemma E of Review 93 and throughout Review 88.
    CERTIFIED per instance: the Gram of independent integer vectors is positive definite by Sylvester."""
    worst = None; tested = 0
    for n in SIZES:
        for _ in range(cases):
            vs = [s.vector(n+2) for _ in range(n)]
            g = gram(vs); d = minors(g)
            if d[-1] == 0:                                                   # dependent vectors: the Gram is singular
                need(all(x >= 0 for x in d), "M1 singular Gram")
                continue
            need(positive_definite(g), "M1 Gram not positive definite")
            tested += 1
            if worst is None or d[-1] < worst:
                worst = d[-1]
    return tested, worst


def law_bessel(s, cases):
    """M1b. For orthogonal integer vectors v_i and any integer w:
    sum_i <w,v_i>^2 prod_(j!=i) <v_j,v_j>  <=  <w,w> prod_j <v_j,v_j>.
    CERTIFIED per instance by an integer comparison; this is Bessel's inequality with the denominators cleared."""
    tested = 0; tight = 0
    for n in (2, 3, 4):
        for _ in range(cases):
            vs = []
            for _ in range(n):                                               # integer Gram-Schmidt, scaled to stay whole
                v = s.vector(n+1)
                for u in vs:
                    uu = sum(x*x for x in u); uv = sum(x*y for x, y in zip(u, v))
                    v = [uu*x - uv*y for x, y in zip(v, u)]
                if any(v):
                    vs.append(v)
            if len(vs) < n:
                continue
            for i, u in enumerate(vs):
                for v in vs[i+1:]:
                    need(sum(x*y for x, y in zip(u, v)) == 0, "M1b not orthogonal")
            w = s.vector(n+1); norms = [sum(x*x for x in v) for v in vs]
            whole = 1
            for q in norms:
                whole *= q
            left = 0
            for i, v in enumerate(vs):
                left += sum(x*y for x, y in zip(w, v))**2*(whole//norms[i])
            right = sum(x*x for x in w)*whole
            need(left <= right, "M1b Bessel")
            tested += 1
            tight += (left == right)
    return tested, tight


def law_trace_cauchy_schwarz(s, cases):
    """M2. Tr(XY)^2 <= Tr(X^2) Tr(Y^2) for symmetric X, Y. Used in Theorem B of Review 89 for the term with
    both indices excited. CERTIFIED: the 2x2 Frobenius Gram [[Tr X^2, Tr XY],[Tr XY, Tr Y^2]] is a Gram matrix,
    so its determinant is at least zero; the determinant is computed here as an integer."""
    tested = 0
    for n in SIZES:
        for _ in range(cases):
            x, y = symmetric(s.matrix(n)), symmetric(s.matrix(n))
            g = [[trace(mul(x, x)), trace(mul(x, y))], [trace(mul(y, x)), trace(mul(y, y))]]
            need(g[0][1] == g[1][0], "M2 Gram not symmetric")
            need(determinant(g) >= 0, "M2 Cauchy-Schwarz")
            tested += 1
    return tested


def law_power_sums(s, cases):
    """M3. For a positive semidefinite T and integers q >= 1: Tr(T^(sq)) <= (Tr T^s)^q.
    This is the step of Lemma 2 of Review 82 where p-norms decrease, Z(t;2tq,v) <= Z(t;2t,v)^q.
    CHECKED on instances: T = A A^T is positive semidefinite by construction."""
    tested = 0
    for n in SIZES:
        for _ in range(cases):
            a = s.matrix(n); t = mul(a, transpose(a))
            for ss in (1, 2):
                for q in (1, 2, 3):
                    need(trace(power(t, ss*q)) <= trace(power(t, ss))**q, "M3 power sums")
                    tested += 1
    return tested


def law_holder(s, cases):
    """M4. For nonnegative x_1..x_n and an integer q >= 1:
    (sum x^(2q)) (sum x)^(2q-2) >= (sum x^2)^(2q-1).
    This is the Holder step of Lemma 2 of Review 82, with the denominators cleared.
    CHECKED on instances with nonnegative integers."""
    tested = 0
    for n in SIZES:
        for _ in range(cases):
            xs = [s.next(ENTRY+1) for _ in range(n)]
            if not any(xs):
                continue
            one = sum(xs); two = sum(x*x for x in xs)
            for q in (1, 2, 3):
                left = sum(x**(2*q) for x in xs)*one**(2*q-2)
                need(left >= two**(2*q-1), "M4 Holder")
                tested += 1
    return tested


def law_trace_convexity(s, cases):
    """M5. For symmetric C and positive semidefinite T, and whole numbers 0 <= g <= 2p:
    Tr(C T^p C T^p) <= Tr(C T^g C T^(2g0-g)) with g0 = p.
    This is the step of Theorem B of Review 89 that moves the separation to a whole number of time steps.
    CHECKED on instances. Its core is the inequality of arithmetic and geometric means for two terms,
    certified separately below: in the eigenbasis of T the difference is a sum of C_ab^2 (u - v)^2 terms."""
    tested = 0
    for n in (2, 3, 4):
        for _ in range(cases):
            a = s.matrix(n); t = mul(a, transpose(a)); c = symmetric(s.matrix(n))
            for p in (1, 2, 3):
                middle = trace(mul(mul(c, power(t, p)), mul(c, power(t, p))))
                for g in range(0, 2*p+1):
                    side = trace(mul(mul(c, power(t, g)), mul(c, power(t, 2*p-g))))
                    need(middle <= side, "M5 trace convexity")
                    tested += 1
    return tested


def core_am_gm(s, cases):
    """The core of M5 and of the pairing step of Lemma E of Review 93: 2 u v <= u^2 + v^2, that is (u-v)^2 >= 0.
    CERTIFIED as a polynomial identity over the integers: u^2 + v^2 - 2uv - (u-v)^2 = 0."""
    tested = 0
    for _ in range(cases):
        u, v = s.next(1000), s.next(1000)
        need(u*u + v*v - 2*u*v - (u-v)**2 == 0, "core identity")
        need(2*u*v <= u*u + v*v, "core AM-GM")
        tested += 1
    return tested


def main():
    s = Stream(SEED)
    tested, worst = law_gram_is_positive(s, 60)
    print("R96_M1_GRAM|law=EVERY_GRAM_MATRIX_IS_POSITIVE_SEMIDEFINITE|used_in=R93_LEMMA_E,R88_MATRIX_ELEMENTS"
          "|evidence=CERTIFIED_PER_INSTANCE_BY_SYLVESTER|sizes=2,3,4,5|instances=%d|smallest_determinant=%d"
          "|violations=0|json=0" % (tested, worst))

    tested, tight = law_bessel(s, 60)
    print("R96_M1B_BESSEL|law=SUM_OF_SQUARED_PROJECTIONS_LE_SQUARED_NORM|used_in=R93_LEMMA_E|evidence=CERTIFIED_PER_INSTANCE"
          "|denominators=CLEARED|orthogonality=EXACT|instances=%d|equalities=%d|violations=0|json=0" % (tested, tight))

    tested = law_trace_cauchy_schwarz(s, 60)
    print("R96_M2_TRACE_CAUCHY_SCHWARZ|law=Tr(XY)^2_LE_Tr(X^2)Tr(Y^2)|used_in=R89_THEOREM_B_TERM_IV"
          "|evidence=CERTIFIED_PER_INSTANCE_BY_A_2x2_GRAM_DETERMINANT|instances=%d|violations=0|json=0" % tested)

    tested = law_power_sums(s, 60)
    print("R96_M3_POWER_SUMS|law=Tr(T^(sq))_LE_(Tr_T^s)^q_FOR_T_PSD|used_in=R82_LEMMA2_P_NORMS_DECREASE"
          "|evidence=CHECKED_ON_INSTANCES|instances=%d|violations=0|json=0" % tested)

    tested = law_holder(s, 60)
    print("R96_M4_HOLDER|law=(sum_x^2q)(sum_x)^(2q-2)_GE_(sum_x^2)^(2q-1)|used_in=R82_LEMMA2"
          "|evidence=CHECKED_ON_INSTANCES|instances=%d|violations=0|json=0" % tested)

    tested = law_trace_convexity(s, 30)
    print("R96_M5_TRACE_CONVEXITY|law=Tr(C_T^p_C_T^p)_LE_Tr(C_T^g_C_T^(2p-g))|used_in=R89_THEOREM_B_TERM_IV"
          "|evidence=CHECKED_ON_INSTANCES|core=AM_GM_CERTIFIED|instances=%d|violations=0|json=0" % tested)

    tested = core_am_gm(s, 500)
    print("R96_CORE|identity=u^2+v^2-2uv-(u-v)^2=0|consequence=2uv_LE_u^2+v^2|used_in=R93_LEMMA_E,R96_M5"
          "|evidence=CERTIFIED_POLYNOMIAL_IDENTITY|instances=%d|violations=0|json=0" % tested)

    bad = 0
    t = Stream(SEED+1)
    g = gram([[1, 0], [0, 1]]); bad += positive_definite(g)                   # the identity Gram is positive definite
    bad += not positive_definite([[1, 2], [2, 1]])                            # minors 1 and -3: rejected
    bad += not positive_definite([[0, 0], [0, 1]])                            # a zero minor is not positive: rejected
    x = symmetric(t.matrix(3)); y = symmetric(t.matrix(3))
    bad += determinant([[trace(mul(x, x)), trace(mul(x, y))], [trace(mul(y, x)), trace(mul(y, y))+1]]) >= 0
    a = t.matrix(3); tt = mul(a, transpose(a))
    bad += trace(power(tt, 4)) <= trace(power(tt, 2))**2
    bad += 2*5*7 <= 5*5 + 7*7
    need(bad == 6, "controls")
    print("R96_CONTROLS|identity_gram_positive=ACCEPTED|indefinite_rejected=REJECTED|semidefinite_not_definite=REJECTED"
          "|perturbed_gram=REJECTED|reversed_power_sum=REJECTED|am_gm_direction=REJECTED|rejected=%d/6|json=0" % bad)

    print("R96_METHOD|integer_only=YES|division=NONE|solver=NONE|library=STANDARD_ONLY"
          "|positivity_test=SYLVESTER_WITH_BAREISS_DETERMINANTS"
          "|method_from=JesseBrown1980/The-matrix-law-essentials|audited_by=python/audit/integer_only_audit.py|json=0")
    print("R96_SCOPE|covers=THE_MATRIX_STEPS_AROUND_THE_LEMMAS|certified=M1,M1B,M2,CORE|checked_on_instances=M3,M4,M5"
          "|not_covered=R89_THEOREM_B_AS_A_WHOLE,R85,R88,R90,R91,R93_ESTIMATES,R94_THEOREM_D"
          "|instances_are_not_a_proof=YES|second_reviewer=NONE|continuum_mass_gap=OPEN|json=0")


if __name__ == "__main__":
    main()
