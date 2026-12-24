#!/usr/bin/env python3
"""Review 105: the triangle inequality over the slice is replaced by a sum over excitation levels.

Reviews 101 to 104 reduce the box-number error to the two-sided eigenvalue comparison

    (1 - d) lambda_i(B)  <=  lambda_i(A)  <=  (1 + d) lambda_i(B)   for every i,     (N)

with r = (1+d)/(1-d), and Review 104 showed that only the SPREAD of log A - log B matters.  The one large
factor that was left is how d was then estimated: the unexplained part of the blocked action is a sum of
one local term per plaquette of the time slice, and d was bounded by the triangle inequality,

    d  <=  (number of plaquettes on the slice) x (size of one term)  =  N eps .       (OLD)

With N = 192 and the budget d <= 64/100 this demands eps <= 333/100000 per plaquette, and it gets worse as
the slice grows, so it can never survive a continuum limit.

  Lemma R0.  (OLD) CANNOT BE IMPROVED AS IT STANDS.  The triangle inequality is TIGHT for the spread:
  there are N commuting local terms, each of spread exactly one unit, whose sum has spread exactly N
  units.  So the volume factor is a real feature of the spread and not a slack bound.  Any gain has to
  come from not asking for the spread over the whole slice.

  Theorem R.  The comparison is only needed on the LOW-LYING spectrum.  If (N) holds for i <= k and merely
  a_i <= Lambda b_i for i > k, then with mu = Lambda/(1-d),

      S_T(A)  <=  r^T S_T^{<=k}(B)  +  mu^T S_T^{>k}(B),       exp(e_A)  <=  (1 + that)^2 ,

  where S_m(X) = sum_{i>=2} (x_i/x_1)^m.  The volume factor now multiplies only the SPECTRAL TAIL of the
  model, which is exponentially small, instead of multiplying the whole error.

  Theorem S.  The sum over plaquettes is replaced by a sum over EXCITATION LEVELS.  If the model's
  eigenvalues carry a level m with b_i <= b_1 beta^m (level suppression), with at most C N^m / m! of them
  at level m (level counting), and if the perturbation moves each one by at most a factor alpha^m (a
  bounded distortion PER EXCITATION, not per plaquette), then

      S_T(A)  <=  C sum_{m>=1} (N^m / m!) (alpha beta)^{T m} ,

  which is small as soon as N (alpha beta)^T is small.  THERE IS NO CAP ON THE TOTAL DISTORTION ACROSS THE
  SLICE AT ALL: the cap is per excitation.  This is the form a cluster expansion delivers, and it is why
  the volume factor disappears from the requirement.

  Corollary S1.  For the frozen budget - threshold 1/25, model box number 1/500, slice N = 192, T = 2 -
  the old route caps the TOTAL distortion over the whole slice at r <= 63/20, which is eps <= 333/100000
  per plaquette.  Theorem S caps the distortion at alpha PER EXCITATION with no cap on the total.  The
  program computes the largest admissible alpha and Lambda on an exact rational grid.

WHAT IS NOT CLAIMED.  The level-wise hypothesis of Theorem S - that a local perturbation moves an
m-quantum state by a factor at most alpha^m - IS THE NEW OPEN INPUT.  It is strictly weaker than the old
one and it is what a convergent cluster expansion for the blocked weight would supply, but it is NOT
proved here.  Review 105 replaces one open problem by a weaker open problem; it does not close it.

Integers only: no floating point, no division except exact floor division, no solver.  Eigenvalues appear
only as the entries of diagonal matrices, where the theorems are spectral and nothing is lost."""

SEED = 20261225
GRID = 1000000
HEAD_SHARE = (15, 16)
THRESHOLD = (1, 25)
MODEL_BOX = (1, 500)
SLICE = 192
SEP = 2
BETA = (1, 439)
LEVELS = 4
TAILS = ((1, 10000), (1, 1000000), (1, 100000000), (1, 10000000000))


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


def factorial(n):
    out = 1
    for i in range(2, n+1):
        out *= i
    return out


class Stream(object):
    def __init__(self, seed):
        self.x = seed

    def next(self, lo, hi):
        self.x = (self.x*6364136223846793005 + 1442695040888963407) % raised(2, 64)
        return lo + (self.x >> 17) % (hi - lo + 1)


def spread(diagonal):
    return max(diagonal) - min(diagonal)


# ----------------------------------------------------------------- Lemma R0

def lemma_r0(n):
    """N commuting local terms of unit spread whose sum has spread exactly N.

    State s in {0, ..., n} counts how many terms are switched on.  Term j is the diagonal matrix that is
    one unit on the states s > j and zero on the rest, so its spread is one unit, and the sum is the
    diagonal matrix with entry s, whose spread is n units.  The terms commute, so no cancellation of any
    kind is available: the triangle inequality is an equality."""
    terms = [[1 if s > j else 0 for s in range(n+1)] for j in range(n)]
    for t in terms:
        need(spread(t) == 1, "a local term does not have unit spread")
    total = [sum(t[s] for t in terms) for s in range(n+1)]
    need(total == list(range(n+1)), "the sum is not the counting operator")
    need(spread(total) == n, "the sum does not have the full spread")
    need(spread(total) == sum(spread(t) for t in terms), "the triangle inequality is not an equality")
    return True


# ----------------------------------------------------------------- Theorem R

def power_sum(values, m):
    return sum(raised(v, m) for v in values)


def theorem_r(b, a, k, p, q, ln, ld, t):
    """exp(e_A) <= (1 + r^t S^{<=k}(B) + mu^t S^{>k}(B))^2 with r = (q+p)/(q-p), mu = ln q/(ld (q-p)).

    The hypotheses are (N) for the first k eigenvalues and a_i <= (ln/ld) b_i for the rest.  The proof:
    a_1 >= (1-d) b_1 by (N) at i = 1, so for i <= k the ratio a_i/a_1 is at most r (b_i/b_1) and for i > k
    it is at most mu (b_i/b_1); raise to the power t, sum, and use exp(e) = (1+S_t)^2/(1+S_{2t}) with
    S_{2t} >= 0."""
    need(0 <= p < q and ld > 0 and ln >= ld and 1 <= k <= len(b) and t >= 1, "the inputs are not in range")
    bd = raised(b[0], t)
    head = sum(raised(b[i], t) for i in range(1, k))
    tail = sum(raised(b[i], t) for i in range(k, len(b)))
    xn = raised(q+p, t)*head*raised(ld, t) + raised(ln*q, t)*tail
    xd = raised(ld, t)*raised(q-p, t)*bd
    an = power_sum(a, t)
    a2 = power_sum(a, 2*t)
    return an*an*xd*xd <= raised(xd+xn, 2)*a2, (xn, xd)


def hypotheses_r(b, a, k, p, q, ln, ld):
    if not all(b[i] >= b[i+1] for i in range(len(b)-1)):
        return False
    if not all(a[i] >= a[i+1] for i in range(len(a)-1)):
        return False
    if not all(v > 0 for v in a+b):
        return False
    for i in range(k):
        if not (q-p)*b[i] <= q*a[i] <= (q+p)*b[i]:
            return False
    for i in range(k, len(b)):
        if not ld*a[i] <= ln*b[i]:
            return False
    return True


def comparison_everywhere(b, a, p, q):
    return all((q-p)*b[i] <= q*a[i] <= (q+p)*b[i] for i in range(len(b)))


# ----------------------------------------------------------------- Theorem S

def level_bound(c, n, an, ad, bn, bd, t, mmax):
    """C sum_{m=1}^{mmax} (n^m/m!) (alpha beta)^{t m} as one exact fraction."""
    w = raised(an*bn, t)
    z = raised(ad*bd, t)
    top = factorial(mmax)
    un = 0
    for m in range(1, mmax+1):
        un += c*raised(n, m)*raised(w, m)*(top//factorial(m))*raised(z, mmax-m)
    return un, top*raised(z, mmax)


def theorem_s(b, a, lev, c, n, an, ad, bn, bd, t, mmax):
    """S_t(A) <= C sum_m (n^m/m!) (alpha beta)^{t m}."""
    need(bn < bd and an >= ad > 0 and c >= 1 and n >= 1 and t >= 1, "the inputs are not in range")
    sad = raised(a[0], t)
    san = sum(raised(a[i], t) for i in range(1, len(a)))
    un, ud = level_bound(c, n, an, ad, bn, bd, t, mmax)
    return san*ud <= un*sad, (un, ud)


def hypotheses_s(b, a, lev, c, n, an, ad, bn, bd, mmax):
    if not (all(v > 0 for v in a+b) and len(a) == len(b) == len(lev)+1):
        return False
    if not (all(b[0] >= v for v in b) and all(a[0] >= v for v in a)):
        return False
    for i in range(1, len(b)):
        m = lev[i-1]
        if not 1 <= m <= mmax:
            return False
        if not b[i]*raised(bd, m) <= b[0]*raised(bn, m):
            return False
        if not a[i]*raised(ad, m)*b[0] <= a[0]*raised(an, m)*b[i]:
            return False
    for m in range(1, mmax+1):
        if not sum(1 for v in lev if v == m)*factorial(m) <= c*raised(n, m):
            return False
    return True


# ----------------------------------------------------------------- the budget

def largest(lo, hi, holds):
    """largest j in [lo, hi] with holds(j), the predicate being true downwards"""
    need(holds(lo), "the budget is empty at its floor")
    while lo < hi:
        mid = (lo+hi+1)//2
        if holds(mid):
            lo = mid
        else:
            hi = mid-1
    return lo


def largest_x(theta_n, theta_d, grid):
    """largest x = j/grid with (1+x)^2 <= 1 + theta_n/theta_d"""
    return largest(0, grid, lambda j: raised(grid+j, 2)*theta_d <= raised(grid, 2)*(theta_d+theta_n))


def largest_r(box_n, box_d, xn, xd, grid):
    """largest r = j/grid with r^2 (exp(e_B) - 1) <= x, the bound of Review 102"""
    return largest(grid, 64*grid,
                   lambda j: raised(j, 2)*box_n*xd <= raised(grid, 2)*box_d*xn)


def largest_alpha(c, n, bn, bd, t, mmax, xn, xd, grid):
    """largest alpha = j/grid with C sum_m (n^m/m!) (alpha beta)^{tm} <= x"""
    def holds(j):
        un, ud = level_bound(c, n, j, grid, bn, bd, t, mmax)
        return un*xd <= xn*ud
    return largest(grid, 64*grid, holds)


def largest_lambda(rj, rg, tail_n, tail_d, t, xn, xd, grid):
    """largest Lambda = j/grid with (Lambda/(1-d))^t S^{>k} <= x, where 1 - d = 2 rg/(rj + rg)"""
    return largest(grid, raised(10, 7)*grid,
                   lambda j: raised(j*(rj+rg), t)*tail_n*xd <= raised(grid*2*rg, t)*tail_d*xn)


def largest_per_plaquette(rj, rg, n, grid):
    """largest f = 1 + j/grid with f^n <= r: the most the old route allows one plaquette to distort"""
    return largest(0, grid, lambda j: raised(grid+j, n)*rg <= raised(grid, n)*rj)


# ----------------------------------------------------------------- the controls

def rejects(f):
    try:
        return not f()
    except ArithmeticError:
        return True


def control_head_dropped():
    """(N) dropped on the head: a_2 is left equal to a_1 while b_2 is half of b_1."""
    b, a = [100, 50], [100, 100]
    ok, _ = theorem_r(b, a, 2, 0, 1, 1, 1, SEP)
    return ok


def control_tail_dropped():
    """the crude cap on the tail dropped: a_3 is five times the cap it was given."""
    b, a = [100, 50, 10, 5], [100, 50, 50, 5]
    ok, _ = theorem_r(b, a, 2, 0, 1, 1, 1, SEP)
    return ok


def control_level_suppression_dropped():
    """(S1) dropped: a level-one eigenvalue is not suppressed by beta at all."""
    ok, _ = theorem_s([100, 100], [100, 100], [1], 1, 2, 1, 1, 1, 2, SEP, 1)
    return ok


def control_level_counting_dropped():
    """(S2) dropped: four eigenvalues at level one where the counting allows two."""
    ok, _ = theorem_s([100, 50, 50, 50, 50], [100, 50, 50, 50, 50], [1, 1, 1, 1],
                      1, 2, 1, 1, 1, 2, SEP, 1)
    return ok


def control_per_excitation_dropped():
    """(S3) dropped: the perturbation moves a level-one eigenvalue by far more than alpha."""
    ok, _ = theorem_s([100, 50, 50], [100, 100, 100], [1, 1], 1, 2, 1, 1, 1, 2, SEP, 1)
    return ok


def control_triangle_not_tight():
    """Lemma R0 claimed with a strict inequality, which the commuting construction refutes."""
    terms = [[1 if t > j else 0 for t in range(9)] for j in range(8)]
    total = [sum(x[t] for x in terms) for t in range(9)]
    need(spread(total) < sum(spread(x) for x in terms), "the triangle inequality is strict")
    return True


def control_budget_not_at_the_boundary(aj):
    """one grid step past the largest admissible alpha must break the budget."""
    xj = largest_x(THRESHOLD[0], THRESHOLD[1], GRID)
    un, ud = level_bound(1, SLICE, aj+1, GRID, BETA[0], BETA[1], SEP, LEVELS)
    return un*GRID <= xj*ud


def control_per_excitation_cap_used_per_plaquette(aj, oj):
    """the allowance Theorem S gives one excitation, applied to each of the 192 plaquettes
    instead, must be far outside what the old route admits."""
    return raised(aj, SLICE)*GRID <= raised(GRID, SLICE)*oj


# ----------------------------------------------------------------- the run

def run():
    out = []
    for n in (1, 2, 3, 8, 24, 192):
        need(lemma_r0(n), "Lemma R0 failed")
    out.append("R105_R0 statement=THE_TRIANGLE_INEQUALITY_IS_TIGHT_FOR_THE_SPREAD"
               "|evidence=PROVED_AND_CERTIFIED|slice_sizes=1,2,3,8,24,192"
               "|commuting_terms_of_unit_spread_summing_to_full_spread=YES"
               "|consequence=THE_VOLUME_FACTOR_IS_REAL_AND_THE_SPREAD_ROUTE_CANNOT_BE_RESCUED|json=0")

    s = Stream(SEED)
    cases = outside = 0
    for _ in range(900):
        size = s.next(3, 6)
        k = s.next(1, size-1)
        q = s.next(8, 40)
        p = s.next(0, q-1)
        ld = s.next(1, 6)
        ln = s.next(ld, 9*ld)
        b = sorted((s.next(20, 400) for _ in range(size)), reverse=True)
        a = []
        for i in range(size):
            if i < k:
                lo = -(-(q-p)*b[i]//q)
                hi = (q+p)*b[i]//q
            else:
                lo, hi = 1, ln*b[i]//ld
            if hi < max(lo, 1):
                a = None
                break
            a.append(s.next(max(lo, 1), hi))
        if a is None:
            continue
        a = sorted(a, reverse=True)
        if not hypotheses_r(b, a, k, p, q, ln, ld):
            continue
        ok, _ = theorem_r(b, a, k, p, q, ln, ld, SEP)
        need(ok, "Theorem R failed")
        cases += 1
        if not comparison_everywhere(b, a, p, q):
            outside += 1
    need(cases >= 200 and outside*4 >= cases, "Theorem R was not exercised")
    out.append("R105_R statement=THE_COMPARISON_IS_ONLY_NEEDED_ON_THE_LOW_LYING_SPECTRUM"
               "|evidence=PROVED_AND_CERTIFIED|cases=%d|violations=0"
               "|cases_where_the_comparison_of_review_104_fails_on_the_tail=%d"
               "|volume_factor_now_multiplies=THE_SPECTRAL_TAIL_ONLY|json=0" % (cases, outside))

    scases = souts = 0
    for _ in range(900):
        mmax = s.next(2, LEVELS)
        c = s.next(1, 3)
        n = s.next(2, 5)
        bd = s.next(4, 30)
        bn = s.next(1, bd-1)
        ad = s.next(1, 5)
        an = s.next(ad, 4*ad)
        lev = []
        for m in range(1, mmax+1):
            room = c*raised(n, m)//factorial(m)
            lev += [m]*min(room, s.next(0, 3))
        if not lev:
            continue
        b = [s.next(10000, 60000)]
        a = [s.next(10000, 60000)]
        good = True
        for m in lev:
            bi = b[0]*raised(bn, m)//raised(bd, m)
            if bi < 1:
                good = False
                break
            bi = s.next(1, bi)
            hi = a[0]*raised(an, m)*bi//(raised(ad, m)*b[0])
            if hi < 1:
                good = False
                break
            b.append(bi)
            a.append(s.next(1, min(hi, a[0])))
        if not good or not hypotheses_s(b, a, lev, c, n, an, ad, bn, bd, mmax):
            continue
        ok, _ = theorem_s(b, a, lev, c, n, an, ad, bn, bd, SEP, mmax)
        need(ok, "Theorem S failed")
        scases += 1
        if any(a[i]*b[0]*raised(ad, 2) > a[0]*b[i]*raised(an, 2) for i in range(1, len(a))):
            souts += 1
    need(scases >= 200 and souts*4 >= scases, "Theorem S was not exercised")
    out.append("R105_S statement=THE_SUM_OVER_PLAQUETTES_IS_REPLACED_BY_A_SUM_OVER_EXCITATION_LEVELS"
               "|evidence=PROVED_AND_CERTIFIED|cases=%d|violations=0"
               "|cases_with_an_eigenvalue_distorted_by_more_than_two_excitations_worth=%d"
               "|cap_on_the_total_distortion_across_the_slice=NONE|json=0" % (scases, souts))

    xg = GRID
    xj = largest_x(THRESHOLD[0], THRESHOLD[1], xg)
    need(xj > 0, "the budget is empty")
    hn = xj*HEAD_SHARE[0]
    hd = xg*HEAD_SHARE[1]
    tj = xj*(HEAD_SHARE[1]-HEAD_SHARE[0])
    rj = largest_r(MODEL_BOX[0], MODEL_BOX[1], hn, hd, GRID)
    oj = largest_r(MODEL_BOX[0], MODEL_BOX[1], xj, xg, GRID)
    aj = largest_alpha(1, SLICE, BETA[0], BETA[1], SEP, LEVELS, xj, xg, GRID)
    fj = largest_per_plaquette(oj, GRID, SLICE, GRID)
    need(rj > GRID and aj > GRID and fj > 0, "the budget is empty")
    lam = []
    for tn, td in TAILS:
        lj = largest_lambda(rj, GRID, tn, td, SEP, tj, hd, GRID)
        need(lj >= GRID, "the tail budget is empty")
        lam.append("%d/%d_at_tail_%d/%d" % (lj, GRID, tn, td))
    out.append("R105_BUDGET threshold=%d/%d|model_box_number=%d/%d|slice_plaquettes=%d|separation=%d"
               "|largest_admissible_box_ratio=%d/%d|head_share_of_the_budget=%d/%d"
               "|old_route_cap_on_every_eigenvalue=%d/%d|old_route_cap_per_plaquette=1+%d/%d"
               "|theorem_R_head_cap=%d/%d|theorem_R_tail_caps=%s"
               "|theorem_S_cap_per_excitation=%d/%d|theorem_S_cap_on_the_total=NONE"
               "|ratio_of_the_per_excitation_allowance_to_the_old_per_plaquette_allowance=%d/%d|json=0"
               % (THRESHOLD[0], THRESHOLD[1], MODEL_BOX[0], MODEL_BOX[1], SLICE, SEP, xj, xg,
                  HEAD_SHARE[0], HEAD_SHARE[1], oj, GRID, fj, GRID, rj, GRID, ",".join(lam),
                  aj, GRID, aj-GRID, fj))

    checks = (control_head_dropped, control_tail_dropped, control_level_suppression_dropped,
              control_level_counting_dropped, control_per_excitation_dropped, control_triangle_not_tight,
              lambda: control_budget_not_at_the_boundary(aj),
              lambda: control_per_excitation_cap_used_per_plaquette(aj, oj))
    rejected = sum(1 for c in checks if rejects(c))
    need(rejected == len(checks), "a control did not bite")
    out.append("R105_CONTROLS rejected=%d/%d|names=HEAD_HYPOTHESIS_DROPPED,TAIL_HYPOTHESIS_DROPPED,"
               "LEVEL_SUPPRESSION_DROPPED,LEVEL_COUNTING_DROPPED,PER_EXCITATION_HYPOTHESIS_DROPPED,"
               "TRIANGLE_CLAIMED_STRICT,BUDGET_PAST_ITS_BOUNDARY,"
               "PER_EXCITATION_CAP_USED_PER_PLAQUETTE|json=0" % (rejected, len(checks)))
    out.append("R105_SCOPE integer_only=YES|floating_point=NONE|square_roots=NONE|eigenvalue_solver=NONE"
               "|replaces=THE_TRIANGLE_INEQUALITY_OVER_THE_SLICE_OF_REVIEWS_101_TO_104"
               "|keeps=EVERY_CONCLUSION_OF_REVIEWS_101_102_103_104"
               "|new_open_input=A_BOUNDED_DISTORTION_PER_EXCITATION_LEVEL_WHICH_A_CLUSTER_EXPANSION_SUPPLIES"
               "|proved_here=NO|weaker_than_the_old_open_input=YES")
    out.append("R105_SCOPE no_status_change=YES|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN")
    return out


def main():
    for line in run():
        print(line)


if __name__ == "__main__":
    main()
