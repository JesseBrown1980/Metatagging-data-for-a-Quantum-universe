#!/usr/bin/env python3
"""Review 119: Review 106's chaining closed by a bootstrap, its quadratic term weighed, its controls repaired.

Review 106 proved a window for the level-m eigenvalues of a perturbed graded operator by applying its
Theorem V0 -- a Schur complement that excludes eigenvalues quadratically in the coupling -- twice: once to
split the levels below m from the rest, once to split level m from the levels above.  The program then
checked the final window by exact eigenvalue counting.  Four things were wrong with the written proof and
with the controls, and none of them was caught by that counting.

  C1  THE SECOND APPLICATION ASSUMED WHAT IT WAS MEANT TO ESTABLISH.  The lower bound d2 that the second
      split uses is valid only if the eigenvalue already lies in the unperturbed level-m window, which is
      the conclusion of that split; and the first split assumes t <= hi_m while the theorem's own
      conclusion places t only in [lo_m - shift, hi_m + shift].  The repair is a bootstrap: the shift is
      the least fixed point of  F(d) = r1/(d1 - d) + r2/(d2 - d),  and a fixed point below any integer
      witness w with F(w) <= w exists because F is increasing on [0, min(d1, d2)).  This review exhibits
      such a witness for every instance and every level, as an exact integer inequality.  THE HOLE IS
      CLOSED, not merely recorded.

  C2  d1 AND d2 IGNORED THE COUPLINGS INSIDE THE BLOCKS THEY SEPARATE.  row_cap is a row sum of the
      DIAGONAL block only, so the off-diagonal blocks between two levels both below m -- which move
      spec(A_{<m}) -- are not covered.  This review measures that push and re-runs the bootstrap of C1
      with d1 and d2 both reduced by it.  The witness survives with room to spare, so the omission
      changes no conclusion; it is recorded, and the bootstrap is now certified against the reduced gaps.

  C3  THE QUADRATIC TERM IS NOT LOAD-BEARING IN THE CERTIFICATION.  Review 106 describes its engine as a
      Schur complement used twice, which is a second-order effect.  Forcing that term to zero and leaving
      only the hygiene constant certifies exactly as many instances as the original.  The algebra of the
      note is right; the certificate does not test it.  Measured here, both ways, on the same instances.

  C4  THE RECEIPT ASSERTED A STEP THE PROGRAM NEVER PERFORMS.  The line
      hypothesis_S3_of_review_105=PROVED_FROM_LOCALITY_IN_THE_LEVEL is withdrawn: nothing in Review 106
      computes alpha or checks 1 + c m eps + K eps^2 <= alpha^m.  The step does go through, and this
      review supplies it: with alpha = 1 + c eps + K eps^2 the inequality holds at every level, the
      binding case being m = 1, where alpha^1 - 1 has no room for the quadratic unless alpha absorbs it.
      Certified as an exact inequality on integer pairs over a grid, not as an asymptotic statement.

  C5  TWO CONTROLS FIRED FOR REASONS UNRELATED TO THEIR CLAIMS.  Both chose a t that is not an eigenvalue
      of A at all, so neither witnessed anything about Theorem V0.  They are replaced by one exact
      witness that does: A = [[3, 2], [2, 0]] has eigenvalues 4 and -1 exactly, and at t = -1 the
      first-order reading dist(t, spec P) <= ||R|| is FALSE while the quadratic reading holds with
      EQUALITY.  That one matrix shows both that the linear reading is unavailable and that the strict
      inequality in V0 cannot be weakened to >=, since >= would exclude a genuine eigenvalue.

WHAT IS NOT CLAIMED.  C1 closes the chaining for the instances Review 106 runs, at its own constants.  It
is not a proof of the chaining for an arbitrary graded operator: the witness is exhibited, not derived in
closed form.  C3 is a measurement of what the certificate tests, not a claim that the quadratic structure
is absent from the mathematics.

Integers only: no floating point, no division except exact floor division and the exact division of the
Bareiss elimination, no fractions module, no square roots, no eigenvalue solver.  The helpers inherited
from Review 106 are copied unchanged so that the instances, the seed and the bands are identical."""

SEED = 20261226
GAMMA = (1, 4)
SIGMA = 2
SCALE = 4096000
LEVELS = 3
DIMS = (1, 3, 3, 3)
EPS = (1, 1000)
CONST = 1
GRID = 1000000
SLICE = 192
INSTANCES = 30
ALPHA_LEVELS = 8
REPORT = 1000000


# ----------------------------------------------- inherited unchanged from Review 106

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


# ----------------------------------------------------------------- rationals as integer pairs

def rle(a, b):
    need(a[1] > 0 and b[1] > 0, "a denominator is not positive")
    return a[0]*b[1] <= b[0]*a[1]


def rlt(a, b):
    need(a[1] > 0 and b[1] > 0, "a denominator is not positive")
    return a[0]*b[1] < b[0]*a[1]


def scaled(a, s):
    need(a[1] > 0, "a denominator is not positive")
    return a[0]*s//a[1]


# ----------------------------------------------------------------- C1: the bootstrap

def window_parts(a, level, m):
    """the pieces Review 106's `window` computes, with the splits that actually exist.

    Returns (lo_m, hi_m, terms), where terms is the list of (r, d) for the real splits:
    the below-split when there are levels below m, the above-split when there are levels above."""
    low, high = band(m)
    inner = row_cap(level, m)
    lo_m, hi_m = low - inner, high + inner
    below = set(range(m))
    above = set(range(m+1, LEVELS+1))
    terms = []
    if below:
        r1 = frobenius(a, level, set(range(m, LEVELS+1)), below)
        plo, _ = band(m-1)
        d1 = plo - row_cap(level, m-1) - hi_m
        terms.append((r1, d1))
    if above:
        r2 = frobenius(a, level, {m}, above)
        _, nhi = band(m+1)
        d2 = lo_m - nhi - row_cap(level, m+1)
        terms.append((r2, d2))
    for _, d in terms:
        need(d > 0, "the level gaps are closed")
    return lo_m, hi_m, terms


def fixed_point_holds(terms, w):
    """F(w) <= w for F(d) = sum r_i/(d_i - d), as one exact integer inequality.

    Clearing the denominators: sum_i r_i prod_{j != i} (d_j - w)  <=  w prod_j (d_j - w)."""
    gaps = [d - w for _, d in terms]
    if any(g <= 0 for g in gaps):
        return False
    whole = 1
    for g in gaps:
        whole *= g
    lhs = 0
    for i, (r, _) in enumerate(terms):
        piece = r
        for j, g in enumerate(gaps):
            if j != i:
                piece *= g
        lhs += piece
    return lhs <= w*whole


def bootstrap_witness(terms, cap):
    """the least integer w >= 0 with F(w) <= w, searched upward; None if none below cap."""
    limit = min(d for _, d in terms)
    for w in range(0, min(cap, limit)):
        if fixed_point_holds(terms, w):
            return w
    return None


def c1_bootstrap(out):
    s = Stream(SEED)
    worst_w, worst_ratio_num, worst_ratio_den, smallest_gap = 0, 0, 1, None
    checked = 0
    for _ in range(INSTANCES):
        level, _, a = graded_instance(s)
        for m in range(LEVELS+1):
            lo_m, hi_m, terms = window_parts(a, level, m)
            w = bootstrap_witness(terms, 1 << 20)
            need(w is not None, "the bootstrap does not close at level %d" % m)
            need(fixed_point_holds(terms, w), "the witness does not satisfy its own inequality")
            need(any(r > 0 for r, _ in terms), "the chaining is trivial: no coupling to bound")
            need(w >= 1, "the witness is zero though the couplings are not")
            need(not fixed_point_holds(terms, w-1), "the witness is not the least one")
            gap = min(d for _, d in terms)
            need(w < gap, "the witness reaches the level gap")
            if w > worst_w:
                worst_w = w
            if smallest_gap is None or gap < smallest_gap:
                smallest_gap = gap
            if w*worst_ratio_den > worst_ratio_num*gap:
                worst_ratio_num, worst_ratio_den = w, gap
            checked += 1
    need(checked == INSTANCES*(LEVELS+1), "not every level of every instance was chained")
    out.append("C1|instances=%d|levels=%d|chainings_certified=%d|largest_witness=%d"
               "|smallest_level_gap=%d|largest_witness_over_gap_x10^6=%d"
               % (INSTANCES, LEVELS+1, checked, worst_w, smallest_gap,
                  worst_ratio_num*REPORT//worst_ratio_den))
    out.append("C1|statement=THE_SHIFT_IS_THE_LEAST_FIXED_POINT_OF_F_AND_A_WITNESS_BOUNDS_IT"
               "|evidence=PROVED_AND_CERTIFIED|the_hole_in_review_106=CLOSED")
    return worst_w, smallest_gap


# ----------------------------------------------------------------- C2: the ignored couplings

def inner_push(a, level, levels_wanted):
    """the largest row sum of entries BETWEEN two distinct levels, both inside `levels_wanted`.

    This is exactly what row_cap -- a row sum of the diagonal block -- does not cover."""
    worst = 0
    n = len(a)
    for i in range(n):
        if level[i] not in levels_wanted:
            continue
        total = 0
        for j in range(n):
            if j == i or level[j] not in levels_wanted or level[j] == level[i]:
                continue
            total += abs(a[i][j])
        if total > worst:
            worst = total
    return worst


def c2_reduced_gaps(out):
    s = Stream(SEED)
    worst_push, worst_share_n, worst_share_d, worst_w = 0, 0, 1, 0
    checked = reductions = 0
    for _ in range(INSTANCES):
        level, _, a = graded_instance(s)
        for m in range(LEVELS+1):
            _, _, terms = window_parts(a, level, m)
            below = set(range(m))
            above = set(range(m+1, LEVELS+1))
            pushes = []
            if below:
                pushes.append(inner_push(a, level, below))
            if above:
                pushes.append(inner_push(a, level, above))
            need(len(pushes) == len(terms), "the pushes and the splits do not line up")
            reduced = [(r, d - p) for (r, d), p in zip(terms, pushes)]
            for (r, d), (_, rd), p in zip(terms, reduced, pushes):
                need(p == 0 or rd < d, "the ignored push was not taken off the gap")
                if p > 0:
                    reductions += 1
                if p > worst_push:
                    worst_push = p
                if p*worst_share_d > worst_share_n*d:
                    worst_share_n, worst_share_d = p, d
            for _, d in reduced:
                need(d > 0, "an ignored coupling closes the level gap at level %d" % m)
            w = bootstrap_witness(reduced, 1 << 20)
            need(w is not None, "the bootstrap does not close against the reduced gaps")
            if w > worst_w:
                worst_w = w
            checked += 1
    need(reductions > 0, "no gap was actually reduced, so nothing was recertified")
    out.append("C2|chainings_recertified_against_reduced_gaps=%d|gaps_actually_reduced=%d"
               "|largest_ignored_push=%d|largest_share_of_its_gap_x10^6=%d|largest_witness=%d"
               % (checked, reductions, worst_push, worst_share_n*REPORT//worst_share_d, worst_w))
    out.append("C2|row_cap_covers_the_diagonal_block_only=TRUE"
               "|conclusions_changed_by_the_omission=0|bootstrap_against_reduced_gaps=HOLDS")


# ----------------------------------------------------------------- C3: weighing the quadratic term

def window_with(a, level, m, quadratic):
    """Review 106's window, with the quadratic term switched on or off."""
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
    shift = (r1//d1 + r2//d2 if quadratic else 0) + 2
    return lo_m - shift, hi_m + shift


def theorem_v_with(a, level, quadratic):
    """Review 106's Theorem V check, with the quadratic term switched on or off."""
    seen = 0
    for m in range(LEVELS+1):
        lo, hi = window_with(a, level, m, quadratic)
        if m > 0:
            plo, _ = window_with(a, level, m-1, quadratic)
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


def c3_weigh_the_quadratic(out):
    tally = {}
    for quadratic in (True, False):
        s = Stream(SEED)
        certified = skipped = violated = 0
        for _ in range(120):
            level, _, a = graded_instance(s)
            verdict = theorem_v_with(a, level, quadratic)
            if verdict is None:
                skipped += 1
            elif verdict:
                certified += 1
            else:
                violated += 1
        tally[quadratic] = (certified, skipped, violated)
        out.append("C3|quadratic_term=%s|certified=%d|skipped=%d|violations=%d"
                   % ("ON" if quadratic else "ZEROED", certified, skipped, violated))
    need(tally[True][2] == 0 and tally[False][2] == 0, "a Theorem V instance is violated")
    need(tally[True][0] == tally[False][0], "the two runs certify different counts")
    need(tally[True][0] > 0, "Theorem V was not exercised")
    out.append("C3|the_quadratic_term_is_load_bearing_in_the_certificate=NO"
               "|the_algebra_of_the_note=CORRECT|what_the_certificate_tests=THE_WINDOW_NOT_THE_ORDER")


# ----------------------------------------------------------------- C4: the alpha the receipt assumed

def alpha_covers(x, y, m):
    """(1 + x + y)^m >= 1 + m x + y, for integer-pair x, y >= 0 and m >= 1."""
    need(m >= 1, "the level is below one")
    need(x[0] >= 0 and y[0] >= 0, "a distortion is negative")
    base = (x[1]*y[1] + x[0]*y[1] + y[0]*x[1], x[1]*y[1])
    lhs = (raised(base[0], m), raised(base[1], m))
    rhs = (x[1]*y[1] + m*x[0]*y[1] + y[0]*x[1], x[1]*y[1])
    return rle(rhs, lhs), lhs, rhs


def c4_alpha(out):
    checked = strict = 0
    for xn in (0, 1, 3, 10, 50):
        for yn in (0, 1, 7, 100):
            x, y = (xn, 1000), (yn, 1000000)
            for m in range(1, ALPHA_LEVELS+1):
                ok, lhs, rhs = alpha_covers(x, y, m)
                need(ok, "alpha does not cover level %d at x=%d y=%d" % (m, xn, yn))
                checked += 1
                if m == 1:
                    need(not rlt(rhs, lhs), "level one is not the binding case")
                    need(rle(lhs, rhs) and rle(rhs, lhs), "level one is not an equality")
                elif xn > 0:
                    need(rlt(rhs, lhs), "the inequality is not strict above level one")
                    strict += 1
    need(checked == 5*4*ALPHA_LEVELS, "the alpha grid was not fully exercised")
    need(strict > 0, "no strict case was seen")
    out.append("C4|alpha=1+c_eps+K_eps^2|grid_points=%d|levels=1..%d|covered=%d|strict_above_level_one=%d"
               % (5*4, ALPHA_LEVELS, checked, strict))
    out.append("C4|binding_case=LEVEL_ONE_WHERE_ALPHA_MUST_ABSORB_THE_QUADRATIC"
               "|review_106_receipt_hypothesis_S3_PROVED_FROM_LOCALITY_IN_THE_LEVEL=WITHDRAWN"
               "|the_step_itself=SUPPLIED_HERE_AND_CERTIFIED")


# ----------------------------------------------------------------- C5: controls that witness something

WITNESS_P = [3]
WITNESS_Q = [0]
WITNESS_R = [[2]]
WITNESS_T = -1
WITNESS_OTHER = 4


def witness_matrix():
    return [[WITNESS_P[0], WITNESS_R[0][0]], [WITNESS_R[0][0], WITNESS_Q[0]]]


def c5_witness(out):
    a = witness_matrix()
    for t in (WITNESS_T, WITNESS_OTHER):
        need(determinant(shifted(a, t, 1)) == 0, "the witness value %d is not an eigenvalue" % t)
    trace = a[0][0] + a[1][1]
    det = a[0][0]*a[1][1] - a[0][1]*a[1][0]
    need(WITNESS_T + WITNESS_OTHER == trace, "the eigenvalues do not sum to the trace")
    need(WITNESS_T*WITNESS_OTHER == det, "the eigenvalues do not multiply to the determinant")
    dp = min(abs(x - WITNESS_T) for x in WITNESS_P)
    dq = min(abs(y - WITNESS_T) for y in WITNESS_Q)
    frob = sum(x*x for row in WITNESS_R for x in row)
    need(dp*dp > frob, "the first-order reading survives at the witness")
    need(dp*dq == frob, "the quadratic reading is not at equality at the witness")
    need(not (dp*dq > frob), "Theorem V0 would exclude a genuine eigenvalue")
    need(theorem_v0(WITNESS_P, WITNESS_Q, WITNESS_R, WITNESS_T, 1) is None,
         "Theorem V0 did not decline at the witness")
    out.append("C5|witness=[[%d,%d],[%d,%d]]|eigenvalues=%d,%d|t=%d|dist_to_spec_P=%d"
               "|frobenius_squared=%d" % (a[0][0], a[0][1], a[1][0], a[1][1],
                                          WITNESS_T, WITNESS_OTHER, WITNESS_T, dp, frob))
    out.append("C5|first_order_reading_dist<=norm=FALSE_AT_A_GENUINE_EIGENVALUE"
               "|quadratic_reading=AT_EQUALITY|strictness_of_V0_cannot_be_weakened_to_>=|V0_declines=YES")
    out.append("C5|review_106_control_V0_WITHOUT_THE_GAP=WITHDRAWN_t_WAS_NOT_IN_SPEC_A"
               "|review_106_control_V0_LINEAR_INSTEAD_OF_QUADRATIC=WITHDRAWN_t_WAS_NOT_IN_SPEC_A")


# ----------------------------------------------------------------- negative controls

def rejects(f):
    try:
        f()
    except ArithmeticError:
        return True
    return False


def control_bootstrap_without_the_gap_room():
    """claiming a witness at or beyond the level gap: the room test must reject it."""
    s = Stream(SEED)
    level, _, a = graded_instance(s)
    _, _, terms = window_parts(a, level, 1)
    gap = min(d for _, d in terms)
    need(fixed_point_holds(terms, gap), "a witness at the gap does not satisfy the inequality")


def control_witness_not_least():
    """claiming the witness one below is also a fixed point: the minimality test must reject it."""
    s = Stream(SEED)
    level, _, a = graded_instance(s)
    _, _, terms = window_parts(a, level, 1)
    w = bootstrap_witness(terms, 1 << 20)
    need(w is not None, "no witness at all")
    need(w > 0 and fixed_point_holds(terms, w-1), "the witness is the least one")


def control_ignored_push_is_zero():
    """claiming row_cap covers the couplings between levels: the push must reject it."""
    s = Stream(SEED)
    level, _, a = graded_instance(s)
    worst = 0
    for m in range(1, LEVELS+1):
        worst = max(worst, inner_push(a, level, set(range(m))))
    need(worst == 0, "a coupling between two levels below m is non-zero")


def control_quadratic_changes_the_count():
    """claiming the quadratic term changes what is certified: the equality must reject it."""
    counts = []
    for quadratic in (True, False):
        s = Stream(SEED)
        certified = 0
        for _ in range(120):
            level, _, a = graded_instance(s)
            if theorem_v_with(a, level, quadratic):
                certified += 1
        counts.append(certified)
    need(counts[0] != counts[1], "the quadratic term changes the certified count")


def control_alpha_without_the_quadratic():
    """claiming alpha = 1 + c eps covers the quadratic: level one must reject it."""
    x, y = (1, 1000), (7, 1000000)
    base = (x[1] + x[0], x[1])
    lhs = (raised(base[0], 1), raised(base[1], 1))
    rhs = (x[1]*y[1] + x[0]*y[1] + y[0]*x[1], x[1]*y[1])
    need(rle(rhs, lhs), "alpha without the quadratic covers level one")


def control_alpha_strict_at_level_one():
    """claiming level one is strict: the equality must reject it."""
    x, y = (3, 1000), (7, 1000000)
    ok, lhs, rhs = alpha_covers(x, y, 1)
    need(ok, "alpha fails at level one")
    need(rlt(rhs, lhs), "level one is an equality, not a strict inequality")


def control_witness_t_not_an_eigenvalue():
    """claiming Review 106's own t = 63 is an eigenvalue: the determinant must reject it."""
    a = [[100, 6], [6, 1]]
    need(determinant(shifted(a, 63, 1)) == 0, "t = 63 is not an eigenvalue of that matrix")


def control_witness_quadratic_strict():
    """claiming the witness clears the quadratic reading strictly: the equality must reject it."""
    dp = min(abs(x - WITNESS_T) for x in WITNESS_P)
    dq = min(abs(y - WITNESS_T) for y in WITNESS_Q)
    frob = sum(x*x for row in WITNESS_R for x in row)
    need(dp*dq > frob, "the witness sits exactly at equality")


CONTROLS = (
    ("BOOTSTRAP_WITHOUT_THE_GAP_ROOM", control_bootstrap_without_the_gap_room),
    ("WITNESS_NOT_LEAST", control_witness_not_least),
    ("IGNORED_PUSH_IS_ZERO", control_ignored_push_is_zero),
    ("QUADRATIC_CHANGES_THE_COUNT", control_quadratic_changes_the_count),
    ("ALPHA_WITHOUT_THE_QUADRATIC", control_alpha_without_the_quadratic),
    ("ALPHA_STRICT_AT_LEVEL_ONE", control_alpha_strict_at_level_one),
    ("WITNESS_T_NOT_AN_EIGENVALUE", control_witness_t_not_an_eigenvalue),
    ("WITNESS_QUADRATIC_STRICT", control_witness_quadratic_strict),
)


def main():
    out = []
    out.append("REVIEW119|seed=%d|instances=%d|levels=%d|dims=%s"
               % (SEED, INSTANCES, LEVELS, ",".join(str(d) for d in DIMS)))
    c1_bootstrap(out)
    c2_reduced_gaps(out)
    c3_weigh_the_quadratic(out)
    c4_alpha(out)
    c5_witness(out)
    rejected = 0
    for name, f in CONTROLS:
        need(rejects(f), "the control %s was not rejected" % name)
        rejected += 1
        out.append("CONTROL|%s|REJECTED" % name)
    out.append("REVIEW119|controls=%d|all_rejected=YES" % rejected)
    out.append("REVIEW119|chaining=CLOSED_BY_BOOTSTRAP|ignored_couplings=MEASURED_AND_SURVIVED"
               "|quadratic_term=NOT_LOAD_BEARING|S3_receipt=WITHDRAWN_AND_SUPPLIED"
               "|two_controls=REPLACED_BY_ONE_EXACT_WITNESS")
    for line in out:
        print(line)


if __name__ == "__main__":
    main()
