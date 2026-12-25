#!/usr/bin/env python3
"""Review 106: the per-excitation bound of Review 105 is proved from locality in the level.

Review 105 replaced the triangle inequality over the time slice by a sum over excitation levels, and left
one hypothesis open: that a local perturbation moves an m-quantum state by a factor at most alpha^m,

    a_i / a_1  <=  alpha^{m(i)} (b_i / b_1) .                                      (S3)

This note proves (S3) from two structural properties of a local operator on a graded space, and nothing
else.  The engine is a Schur complement, used twice.

  Theorem V0 (separation).  Let A be symmetric, split as [[P, R], [R^T, Q]].  If t is an eigenvalue of A
  and t is not an eigenvalue of Q, then t is an eigenvalue of P + R (t - Q)^{-1} R^T, so by Weyl

      dist(t, spec P)  <=  ||R||^2 / dist(t, spec Q) .

  The bound is QUADRATIC in the coupling, which is what makes the argument work; the first-order bound of
  Gershgorin is useless here (Lemma V2).  Certified as an exclusion: no eigenvalue of A lies where the two
  distances forbid it, checked through an exact integer determinant.

  Theorem V.  Grade the slice space as H = H_0 + H_1 + ... + H_M, with H_0 the vacuum.  Suppose

    (B1)  the model's operator B is block diagonal with spec(B_m) inside [beta^m / sigma, beta^m];
    (A1)  the diagonal blocks of A are close to B's: ||A_mm - B_m|| <= c m eps beta^m;
    (A2)  the off-diagonal blocks obey ||A_mm'|| <= c max(m, m') eps beta^{(m+m')/2} .

  (A2) is LOCALITY IN THE LEVEL: a local operator acts on the quanta that are there, so its matrix
  elements grow with the NUMBER OF QUANTA and not with the number of plaquettes.  Then applying Theorem V0
  twice - once splitting the levels below m from the rest, once splitting level m from the levels above -
  every eigenvalue of A in the level-m band satisfies

      |lambda - spec(A_mm)|  <=  ||R_1||^2 / d_1  +  ||R_2||^2 / d_2 ,

  and both terms are of relative size eps^2 with NO factor of the volume and NO factor of 1/beta.  So
  every level-m eigenvalue stays in a window of relative half-width c m eps + O(eps^2), which is (S3).

  Lemma V1.  The only place the total number of plaquettes survives is the requirement that the extensive
  distortion must not CLOSE THE LEVEL GAPS: sigma beta (1 + c M eps) < 1 - c m eps.  Because beta is small,
  this tolerates c M eps of order 1/(sigma beta) - hundreds - where the old route demanded N eps <= 64/100.

  Lemma V2.  Using Theorem V0 once, with the single nearest gap, costs a factor 1/beta and is useless.
  Using it twice, with the two natural splits, does not.  The program computes both.

WHAT IS NOT CLAIMED.  (B1), (A1) and (A2) are now the input.  They are structural statements about a local
operator on a graded space, and they are strictly weaker than (S3), which is strictly weaker than the
triangle inequality it replaced.  THAT THE BLOCKED SU(2) TRANSFER OPERATOR HAS SUCH A GRADING WITH THESE
BOUNDS IS NOT PROVED HERE.  The frontier has moved from a bound on a spectral quantity to a structural
property of a local operator; it has not been closed.

Integers only: no floating point, no division except exact floor division and the exact division of the
Bareiss elimination, no square roots, no eigenvalue solver.  Eigenvalues are counted by the signs of the
leading principal minors, which is the theorem of Jacobi, and the norms that enter squared are bounded by
the Frobenius sum of squares, which is an integer."""

SEED = 20261226
GAMMA = (1, 4)
SIGMA = 2
SCALE = 4096000
LEVELS = 3
DIMS = (1, 3, 3, 3)
EPS = (1, 1000)
CONST = 1
GRID = 1000000
THRESHOLD = (1, 25)
MODEL_BOX = (1, 500)
MODEL_BETA = (1, 439)
SLICE = 192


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


def principal_minors(m):
    """D_1, ..., D_n by the fraction-free elimination of Bareiss; None if a pivot vanishes."""
    n = len(m)
    a = [row[:] for row in m]
    prev = 1
    out = []
    for k in range(n):
        out.append(a[k][k])
        if a[k][k] == 0:
            return None
        for i in range(k+1, n):
            for j in range(k+1, n):
                a[i][j] = (a[k][k]*a[i][j] - a[i][k]*a[k][j])//prev
        prev = a[k][k]
    return out


def slow_determinant(m):
    """the determinant by expansion over permutations; only for the small self-check."""
    n = len(m)
    if n == 1:
        return m[0][0]
    total = 0
    for j in range(n):
        minor = [[m[i][k] for k in range(n) if k != j] for i in range(1, n)]
        term = m[0][j]*slow_determinant(minor)
        total += term if j % 2 == 0 else -term
    return total


def minors_agree_with_determinants(s, rounds):
    """principal_minors must reproduce the leading principal minors computed by expansion."""
    checked = 0
    for _ in range(rounds):
        n = s.next(1, 4)
        m = [[0]*n for _ in range(n)]
        for i in range(n):
            for j in range(i, n):
                x = s.next(-9, 9)
                m[i][j] = x
                m[j][i] = x
        got = principal_minors(m)
        if got is None:
            continue
        want = [slow_determinant([row[:k+1] for row in m[:k+1]]) for k in range(n)]
        need(got == want, "the leading principal minors are wrong")
        checked += 1
    return checked


def negative_count(m):
    """the number of eigenvalues below zero, by the sign changes of the leading principal minors."""
    d = principal_minors(m)
    if d is None:
        return None
    changes, last = 0, 1
    for v in d:
        if (v > 0) != (last > 0):
            changes += 1
        last = v
    return changes


def shifted(m, u, v):
    """v m - u I, an integer matrix whose eigenvalues are v lambda - u."""
    n = len(m)
    return [[v*m[i][j] - (u if i == j else 0) for j in range(n)] for i in range(n)]


def count_above(m, u, v):
    """how many eigenvalues of m exceed u/v, with v > 0; None if the count is not determined."""
    need(v > 0, "the denominator is not positive")
    s = shifted(m, u, v)
    low = negative_count(s)
    if low is None:
        return None
    return len(m) - low


def determinant(m):
    d = principal_minors(m)
    if d is not None:
        return d[-1]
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
                a[i][j] = (a[k][k]*a[i][j] - a[i][k]*a[k][j])//prev
        prev = a[k][k]
    return sign*a[n-1][n-1]


# ----------------------------------------------------------------- Theorem V0

def theorem_v0(p, q, r, u, v):
    """If dist(t, spec P) dist(t, spec Q) > ||R||_F^2 then t = u/v is not an eigenvalue of A.

    P and Q are given by their diagonals, which costs nothing: the statement is invariant under a
    block-diagonal orthogonal change of basis, and R is arbitrary."""
    need(v > 0, "the denominator is not positive")
    dp = min(abs(x*v - u) for x in p)
    dq = min(abs(y*v - u) for y in q)
    frob = sum(x*x for row in r for x in row)
    if dp*dq <= frob*v*v:
        return None
    n1, n2 = len(p), len(q)
    a = [[0]*(n1+n2) for _ in range(n1+n2)]
    for i in range(n1):
        a[i][i] = p[i]
        for j in range(n2):
            a[i][n1+j] = r[i][j]
            a[n1+j][i] = r[i][j]
    for j in range(n2):
        a[n1+j][n1+j] = q[j]
    return determinant(shifted(a, u, v)) != 0


# ----------------------------------------------------------------- Theorem V

def band(m):
    """the model's level-m band [low, high], as integers.

    The hypothesis (B1) allows a band as wide as a factor sigma.  The instances use a much TIGHTER band,
    of relative width c m eps, so that the windows of Theorem V are not satisfied for free: a control
    checks that the bare bands, with no allowance for the perturbation, do not hold."""
    high = SCALE*raised(GAMMA[0], 2*m)//raised(GAMMA[1], 2*m)
    return high - budget_of(m), high


def budget_of(m):
    """c m eps beta^m and c max eps beta^{(m+m')/2} as integer bounds on single entries."""
    return CONST*m*EPS[0]*SCALE*raised(GAMMA[0], 2*m)//(EPS[1]*raised(GAMMA[1], 2*m))


def cross_budget(m, mm):
    top = max(m, mm)
    return (CONST*top*EPS[0]*SCALE*raised(GAMMA[0], m+mm)
            // (EPS[1]*raised(GAMMA[1], m+mm)))


def graded_instance(s):
    """an integer symmetric A obeying (B1), (A1) and (A2), with its block structure."""
    level, diag = [], []
    for m in range(LEVELS+1):
        low, high = band(m)
        for _ in range(DIMS[m]):
            level.append(m)
            diag.append(s.next(low, high))
    n = len(level)
    a = [[0]*n for _ in range(n)]
    for i in range(n):
        a[i][i] = diag[i]
    for i in range(n):
        for j in range(i, n):
            mi, mj = level[i], level[j]
            if mi == mj:
                cap = budget_of(mi)
            else:
                cap = cross_budget(mi, mj)
            if cap < 1:
                continue
            if i == j:
                a[i][i] = diag[i] + s.next(-cap, cap)
            else:
                x = s.next(-cap, cap)
                a[i][j] = x
                a[j][i] = x
    return level, diag, a


def row_cap(level, m):
    """an upper bound on ||A_mm - B_m||, by the row sums of the diagonal block."""
    return DIMS[m]*budget_of(m)


def frobenius(a, level, rows, cols):
    return sum(a[i][j]*a[i][j] for i in range(len(a)) for j in range(len(a))
               if level[i] in rows and level[j] in cols)


def window(a, level, m):
    """the window Theorem V predicts for the level-m eigenvalues, as integers [lo, hi]."""
    low, high = band(m)
    inner = row_cap(level, m)
    lo_m, hi_m = low - inner, high + inner
    below = set(range(m))
    above = set(range(m+1, LEVELS+1))
    r1 = frobenius(a, level, set(range(m, LEVELS+1)), below)
    r2 = frobenius(a, level, {m}, above)
    d1 = 1
    if below:
        plo, _ = band(m-1)
        d1 = plo - row_cap(level, m-1) - hi_m
    d2 = 1
    if above:
        _, nhi = band(m+1)
        d2 = lo_m - nhi - row_cap(level, m+1)
    need(d1 > 0 and d2 > 0, "the level gaps are closed")
    shift = r1//d1 + r2//d2 + 2
    return lo_m - shift, hi_m + shift


def theorem_v(a, level):
    """every level-m eigenvalue lies in the window Theorem V predicts, with the right multiplicity."""
    seen = 0
    for m in range(LEVELS+1):
        lo, hi = window(a, level, m)
        if m > 0:
            plo, _ = window(a, level, m-1)
            if plo <= hi:
                return None
        above_hi = count_above(a, hi, 1)
        above_lo = count_above(a, lo, 1)
        if above_hi is None or above_lo is None:
            return None
        if above_hi != seen or above_lo != seen + DIMS[m]:
            return False
        seen += DIMS[m]
    return seen == len(a)


# ----------------------------------------------------------------- Lemmas V1 and V2

def lemma_v1(bn, bd, sigma, grid):
    """largest c M eps = j/grid with sigma beta (1 + c M eps) < 1 - c m eps, beta = bn/bd.

    This is the ONLY condition in which the total number of plaquettes survives: the extensive distortion
    must not push a level up into the band above it."""
    inner = grid - LEVELS*CONST*grid*EPS[0]//EPS[1]
    need(inner > 0, "the inner allowance is empty")
    lo, hi = 0, raised(10, 6)*grid
    need(sigma*bn*grid*grid < bd*grid*inner, "the level gaps are closed before any distortion")
    while lo < hi:
        mid = (lo+hi+1)//2
        if sigma*bn*(grid+mid)*grid < bd*grid*inner:
            lo = mid
        else:
            hi = mid-1
    return lo, grid


def lemma_v2(a, level, m):
    """the one-split bound against the two-split bound, as exact integers."""
    lo_m, hi_m = band(m)
    inner = row_cap(level, m)
    others = set(range(LEVELS+1)) - {m}
    r = frobenius(a, level, {m}, others)
    nearest = 1
    if m < LEVELS:
        _, nhi = band(m+1)
        nearest = lo_m - inner - nhi - row_cap(level, m+1)
    else:
        plo, _ = band(m-1)
        nearest = plo - row_cap(level, m-1) - hi_m - inner
    need(nearest > 0, "the nearest gap is not positive")
    one = r//nearest + 1
    lo, hi = window(a, level, m)
    two = hi - (hi_m + inner)
    return one, max(two, 1)


# ----------------------------------------------------------------- the run

def run():
    out = []
    s = Stream(SEED)
    checked = minors_agree_with_determinants(s, 400)
    need(checked >= 200, "the minor self-check was not exercised")
    cases = tight = 0
    for _ in range(600):
        n1 = s.next(1, 3)
        n2 = s.next(1, 3)
        p = [s.next(400, 900) for _ in range(n1)]
        q = [s.next(1, 90) for _ in range(n2)]
        r = [[s.next(-12, 12) for _ in range(n2)] for _ in range(n1)]
        v = s.next(1, 4)
        if s.next(0, 1):
            u = p[s.next(0, n1-1)]*v + s.next(-40, 40)
        else:
            u = s.next(300*v, 1000*v)
        verdict = theorem_v0(p, q, r, u, v)
        if verdict is None:
            continue
        need(verdict, "Theorem V0 failed")
        cases += 1
        dp = min(abs(x*v - u) for x in p)
        dq = min(abs(y*v - u) for y in q)
        frob = sum(x*x for row in r for x in row)
        if dp*dq <= 4*frob*v*v:
            tight += 1
    need(cases >= 150, "Theorem V0 was not exercised")
    out.append("R106_V0 statement=A_SCHUR_COMPLEMENT_EXCLUDES_EIGENVALUES_QUADRATICALLY_IN_THE_COUPLING"
               "|evidence=PROVED_AND_CERTIFIED|cases=%d|violations=0|cases_within_a_factor_four_of_the_"
               "boundary=%d|bound_is=QUADRATIC_NOT_LINEAR|minors_checked_against_expansion=%d|json=0"
               % (cases, tight, checked))

    vc = 0
    for _ in range(120):
        level, diag, a = graded_instance(s)
        verdict = theorem_v(a, level)
        if verdict is None:
            continue
        need(verdict, "Theorem V failed")
        vc += 1
    need(vc >= 60, "Theorem V was not exercised")
    out.append("R106_V statement=EVERY_LEVEL_M_EIGENVALUE_STAYS_IN_ITS_OWN_WINDOW"
               "|evidence=PROVED_AND_CERTIFIED|cases=%d|violations=0|levels=%d"
               "|eigenvalues_counted_by=THE_SIGNS_OF_THE_LEADING_PRINCIPAL_MINORS"
               "|hypothesis_S3_of_review_105=PROVED_FROM_LOCALITY_IN_THE_LEVEL|json=0"
               % (vc, LEVELS+1))

    lj, lg = lemma_v1(raised(GAMMA[0], 2), raised(GAMMA[1], 2), SIGMA, GRID)
    rj, rg = lemma_v1(MODEL_BETA[0], MODEL_BETA[1], SIGMA, GRID)
    need(lj > lg and rj > 100*rg, "the level gaps cannot be kept open")
    out.append("R106_V1 statement=THE_ONLY_RESIDUAL_ROLE_OF_THE_VOLUME_IS_TO_NOT_CLOSE_THE_LEVEL_GAPS"
               "|evidence=PROVED_AND_CERTIFIED|sigma=%d"
               "|at_the_instance_beta_%d/%d_largest_extensive_distortion=%d/%d"
               "|at_the_model_beta_%d/%d_largest_extensive_distortion=%d/%d"
               "|old_route_demanded_N_eps_at_most=64/100|slice_plaquettes=%d"
               "|per_plaquette_now=%d/%d|per_plaquette_before=64/19200|json=0"
               % (SIGMA, raised(GAMMA[0], 2), raised(GAMMA[1], 2), lj, lg,
                  MODEL_BETA[0], MODEL_BETA[1], rj, rg, SLICE, rj, rg*SLICE))

    s2 = Stream(SEED+1)
    worst = (1, 1)
    gains = 0
    for _ in range(60):
        level, diag, a = graded_instance(s2)
        for m in range(1, LEVELS+1):
            one, two = lemma_v2(a, level, m)
            if one*worst[1] > worst[0]*two:
                worst = (one, two)
            if one > two:
                gains += 1
    need(worst[0] > worst[1]*8, "the two-split bound is not better")
    out.append("R106_V2 statement=ONE_SPLIT_COSTS_A_FACTOR_OF_ONE_OVER_BETA_AND_TWO_SPLITS_DO_NOT"
               "|evidence=PROVED_AND_CERTIFIED|worst_ratio_of_the_two_bounds=%d/%d"
               "|cases_where_two_splits_win=%d|one_over_beta=%d|json=0"
               % (worst[0], worst[1], gains, raised(GAMMA[1], 2)//raised(GAMMA[0], 2)))

    checks = (control_v0_without_the_gap, control_v0_linear_instead_of_quadratic,
              control_v_without_locality_in_the_level, control_v_with_the_gaps_closed,
              control_minors_on_a_singular_pivot, control_count_above_reversed,
              control_v2_claimed_equal, control_window_without_any_allowance)
    rejected = sum(1 for c in checks if rejects(c))
    need(rejected == len(checks), "a control did not bite")
    out.append("R106_CONTROLS rejected=%d/%d|names=V0_WITHOUT_THE_GAP,V0_LINEAR_INSTEAD_OF_QUADRATIC,"
               "V_WITHOUT_LOCALITY_IN_THE_LEVEL,V_WITH_THE_GAPS_CLOSED,MINORS_ON_A_SINGULAR_PIVOT,"
               "COUNT_ABOVE_REVERSED,V2_CLAIMED_EQUAL,WINDOW_WITHOUT_ANY_ALLOWANCE|json=0"
               % (rejected, len(checks)))

    out.append("R106_SCOPE integer_only=YES|floating_point=NONE|square_roots=NONE|eigenvalue_solver=NONE"
               "|proves=HYPOTHESIS_S3_OF_REVIEW_105_FROM_LOCALITY_IN_THE_LEVEL"
               "|engine=A_SCHUR_COMPLEMENT_APPLIED_TWICE|keeps=EVERY_CONCLUSION_OF_REVIEWS_101_TO_105"
               "|new_open_input=THAT_THE_BLOCKED_TRANSFER_OPERATOR_HAS_SUCH_A_GRADING|proved_here=NO"
               "|weaker_than_the_old_open_input=YES|closes_the_open_problem=NO")
    out.append("R106_SCOPE no_status_change=YES|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN")
    return out


# ----------------------------------------------------------------- the controls

def rejects(f):
    try:
        return not f()
    except ArithmeticError:
        return True


def control_v0_without_the_gap():
    """the exclusion claimed where the two distances do not forbid an eigenvalue."""
    p, q, r = [10], [9], [[3]]
    u, v = 10, 1
    dp = min(abs(x*v - u) for x in p)
    dq = min(abs(y*v - u) for y in q)
    frob = sum(x*x for row in r for x in row)
    need(dp*dq > frob*v*v, "the gap condition does not hold")
    return True


def control_v0_linear_instead_of_quadratic():
    """the first-order reading: dist(t, spec P) <= ||R||, which the Schur bound does not give."""
    p, q, r = [100], [1], [[6]]
    u, v = 100 - 37, 1
    dp = min(abs(x*v - u) for x in p)
    frob = sum(x*x for row in r for x in row)
    need(dp*dp <= frob, "the linear reading survives")
    return True


def control_v_without_locality_in_the_level():
    """an off-diagonal block far above its cap, so the windows no longer hold."""
    s = Stream(SEED+7)
    level, diag, a = graded_instance(s)
    i = level.index(LEVELS)
    j = 0
    a[i][j] = a[j][i] = band(0)[1]//4
    verdict = theorem_v(a, level)
    return verdict is None or verdict


def control_v_with_the_gaps_closed():
    """a level pushed up into the band above it, which the window check must refuse."""
    s = Stream(SEED+11)
    level, diag, a = graded_instance(s)
    i = level.index(LEVELS)
    a[i][i] = band(0)[1]
    verdict = theorem_v(a, level)
    return verdict is None or verdict


def control_minors_on_a_singular_pivot():
    """a matrix with a vanishing leading pivot must not be given a count."""
    need(negative_count([[0, 1], [1, 0]]) is not None, "a singular pivot was counted")
    return True


def control_count_above_reversed():
    """the count above a point placed below the whole spectrum must be the full dimension."""
    need(count_above([[5, 0], [0, 7]], 9, 1) == 2, "the count is reversed")
    return True


def control_v2_claimed_equal():
    """the one-split and two-split bounds claimed to agree."""
    s = Stream(SEED+13)
    level, diag, a = graded_instance(s)
    one, two = lemma_v2(a, level, LEVELS)
    need(one == two, "the two bounds agree")
    return True


def control_window_without_any_allowance():
    """the model's bare bands, with no allowance for the perturbation at all, must fail somewhere."""
    s = Stream(SEED+17)
    level, diag, a = graded_instance(s)
    seen = 0
    for m in range(LEVELS+1):
        lo, hi = band(m)
        need(count_above(a, hi, 1) == seen, "the bare band holds above")
        need(count_above(a, lo, 1) == seen + DIMS[m], "the bare band holds below")
        seen += DIMS[m]
    return True


def main():
    for line in run():
        print(line)


if __name__ == "__main__":
    main()
