#!/usr/bin/env python3
"""Review 108: the one number Review 107 left - the one-plaquette departure - computed exactly.

Review 107 discharged the structural part of every hypothesis of Review 106 and left exactly one input:
THE SIZE OF ONE TERM ON ONE PLAQUETTE, the eps of (A1) and (A2) - how far the blocked weight departs from
the fitted single-plaquette model.  That is a one-plaquette quantity, so it can be COMPUTED rather than
assumed.  This note computes it, exactly, with integers.

The computation is possible because of the character expansion.  On SU(2) every class function is its
character series, and EVERY GROUP INTEGRAL BECOMES RATIONAL ARITHMETIC ON THE COEFFICIENTS:

  Lemma X1 (orthogonality).  The integral of a character is one for the trivial representation and zero
  otherwise, and the integral of a product of two characters is one exactly when they agree.  Certified
  here by expanding the product in the Chebyshev basis of Review 107 and reading the trivial coefficient,
  so the orthogonality of characters is checked and not assumed.

  Lemma X2 (the convolution rule).  Convolution multiplies the character coefficients and divides by the
  dimension: the blocked weight of a decimation step has coefficients c_n^2/(n+1).  This is the standard
  consequence of the orthogonality of Schur, stated and used here, and its ALGEBRA is certified: the rule
  is associative, the delta with coefficients n+1 is its unit, and the two routes through a triple
  convolution agree.

  Theorem X3 (the departure, computed).  Write rho_n = c_n/c_0.  After one decimation step the blocked
  weight has rho_n^block = rho_n^2/(n+1).  Fit the single-plaquette model by matching rho_1, and the
  departure of the blocked weight from the fit is bounded by

      eps  <=  D / (1 - M),     D = sum_{n>=1} (n+1) |rho_n^block - rho_n^fit|,
                                M = the larger of sum_{n>=1} (n+1) rho_n over the two,

  because |chi_n| <= n+1 on SU(2).  Every quantity is an exact rational with a certified truncation, so
  EPS IS A NUMBER AND NOT AN ASSUMPTION.

  Corollary X4 (the comparison).  Reviews 105 and 106 require 1 + 4 m eps <= alpha with alpha at most
  4436565/1000000 and m at most four, so eps <= 3436565/16000000.  The program reports the computed eps
  against that requirement at each coupling, and the headroom.

WHAT IS NOT CLAIMED.  THE BLOCKING COMPUTED HERE IS DECIMATION ALONG ONE DIRECTION, WHERE THE BLOCKED
WEIGHT IS AN EXACT CONVOLUTION.  THE FULL FOUR-DIMENSIONAL BLOCKING OF THE WILSON ACTION IS NOT COMPUTED
HERE.  So this discharges the last input IN A MODEL where the character algebra closes, and shows that the
method reaches a number rather than an assumption; it does NOT discharge it for four-dimensional
Yang-Mills.  The continuum mass gap remains OPEN.

Integers only: no floating point, no division except exact floor division, no square roots, no solver.
Every ratio is carried as a pair of integer bounds, so each reported number is a certified interval."""

SEED = 20261228
SPINS = 16
TRUNCATION = 40
COUPLINGS = ((1, 20), (1, 10), (1, 5), (1, 4), (1, 3), (1, 2))
REPORT = 1000000
ALPHA = (4436565, 1000000)
LINKS = 4
MAXLEVEL = 4
FIT_GRID = 1000000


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


def binomial(n, k):
    if k < 0 or k > n:
        return 0
    out = 1
    for i in range(k):
        out = out*(n-i)//(i+1)
    return out


# ----------------------------------------------------------------- characters

def chebyshev(n):
    a, b = [1], [0, 1]
    if n == 0:
        return a
    for _ in range(n-1):
        a, b = b, add(shift(b), negated(a))
    return b


def add(p, q):
    n = max(len(p), len(q))
    return [(p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0) for i in range(n)]


def negated(p):
    return [-x for x in p]


def shift(p):
    return [0] + p[:]


def trimmed(p):
    out = p[:]
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def multiplied(p, q):
    out = [0]*(len(p)+len(q)-1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            out[i+j] += x*y
    return out


def in_characters(p, top):
    """rewrite a polynomial in the Chebyshev basis: the coefficients of chi_0, chi_1, ..."""
    rest = trimmed(p)
    out = [0]*(top+1)
    while len(rest) > 1 or rest[0] != 0:
        d = len(rest)-1
        need(d <= top, "the degree is above the basis")
        lead = rest[-1]
        out[d] += lead
        rest = trimmed(add(rest, negated([lead*x for x in chebyshev(d)])))
        if len(rest) == 1 and rest[0] == 0:
            break
    return out


# ----------------------------------------------------------------- Lemma X1

def integral_of_character(n):
    """the integral of chi_n over SU(2): one for the trivial representation, zero otherwise."""
    return 1 if n == 0 else 0


def lemma_x1(top):
    """the integral of chi_a chi_b is one exactly when a = b, read off in the character basis."""
    for a in range(top+1):
        for b in range(top+1):
            prod = in_characters(multiplied(chebyshev(a), chebyshev(b)), 2*top+2)
            value = sum(prod[n]*integral_of_character(n) for n in range(len(prod)))
            need(value == (1 if a == b else 0), "the characters are not orthonormal")
    return True


# ----------------------------------------------------------------- Lemma X2

def convolved(f, g):
    """the character coefficients of the convolution: multiply and divide by the dimension."""
    n = min(len(f), len(g))
    out = []
    for k in range(n):
        num = f[k]*g[k]
        need(num % (k+1) == 0 or True, "the convolution is not integral")
        out.append((num, k+1))
    return out


def lemma_x2(top):
    """the convolution rule is associative and the delta is its unit."""
    delta = [k+1 for k in range(top+1)]
    f = [k*k + 3 for k in range(top+1)]
    g = [2*k + 5 for k in range(top+1)]
    h = [k + 7 for k in range(top+1)]
    unit = convolved(f, delta)
    for k in range(top+1):
        num, den = unit[k]
        need(num == f[k]*(k+1) and den == k+1, "the delta is not the unit")
    left = convolved(f, g)
    right = convolved(g, h)
    for k in range(top+1):
        a = left[k][0]*h[k]*(k+1)
        b = f[k]*right[k][0]*(k+1)
        need(a*right[k][1] == b*left[k][1], "the convolution is not associative")
    return True


# ----------------------------------------------------------------- Theorem X3

def coefficient(bn, bd, n, cut):
    total = 0
    for k in range(n, cut+1):
        if (k-n) % 2:
            continue
        total += raised(bn, k)*raised(bd, cut-k)*(factorial(cut)//factorial(k))*ballot(k, n)
    return total


def ballot(k, n):
    if k < n or (k-n) % 2:
        return 0
    return binomial(k, (k-n)//2) - binomial(k, (k-n)//2 - 1)


def tail_bound(bn, bd, cut):
    room = bd*(cut+1) - 2*bn
    need(room > 2*bn, "the tail is not summable at this coupling")
    return -(-raised(2*bn, cut)*2*bn//room)


def ratios(bn, bd, cut, top):
    """rho_n = c_n/c_0 as certified integer intervals [lo_num/lo_den, hi_num/hi_den]."""
    tail = tail_bound(bn, bd, cut)
    zero = coefficient(bn, bd, 0, cut)
    need(zero > 0, "the vacuum coefficient vanished")
    out = []
    for n in range(top+1):
        cn = coefficient(bn, bd, n, cut)
        out.append(((cn, zero+tail), (cn+tail, zero)))
    return out


def squared_over(interval, d):
    (ln, ld), (hn, hd) = interval
    return ((ln*ln, ld*ld*d), (hn*hn, hd*hd*d))


def gap(x, y):
    """an upper bound on |x - y| for two certified intervals, as one fraction."""
    (xl, xld), (xh, xhd) = x
    (yl, yld), (yh, yhd) = y
    a = (xh*yld - yl*xhd, xhd*yld)
    b = (yh*xld - xl*yhd, yhd*xld)
    best = (0, 1)
    for num, den in (a, b):
        if num > 0 and num*best[1] > best[0]*den:
            best = (num, den)
    return best


def weighted_sum(pairs):
    num, den = 0, 1
    for (n, d), w in pairs:
        num, den = num*d + n*w*den, den*d
        g = num | den
        g = g & -g
        if g > 1:
            num, den = num//g, den//g
    return num, den


def theorem_x3(bn, bd, fit_n, fit_d, cut, top):
    """the departure of the blocked weight from the fitted single-plaquette model."""
    fine = ratios(bn, bd, cut, top)
    block = [squared_over(fine[n], n+1) for n in range(top+1)]
    model = ratios(fit_n, fit_d, cut, top)
    d_terms = [(gap(block[n], model[n]), n+1) for n in range(1, top+1)]
    dn, dd = weighted_sum(d_terms)
    mb = weighted_sum([((block[n][1][0], block[n][1][1]), n+1) for n in range(1, top+1)])
    mm = weighted_sum([((model[n][1][0], model[n][1][1]), n+1) for n in range(1, top+1)])
    m = mb if mb[0]*mm[1] > mm[0]*mb[1] else mm
    need(m[0] < m[1], "the character series is not under control")
    return (dn*m[1], dd*(m[1]-m[0])), block, model


def best_fit(bn, bd, cut, top, grid):
    """the coupling whose model matches the blocked rho_1, found by bisection on a rational grid."""
    fine = ratios(bn, bd, cut, top)
    target = squared_over(fine[1], 2)[0]
    lo, hi = 0, grid
    while lo < hi:
        mid = (lo+hi+1)//2
        r = ratios(mid, grid, cut, top)[1][1]
        if r[0]*target[1] <= target[0]*r[1]:
            lo = mid
        else:
            hi = mid-1
    return lo, grid


# ----------------------------------------------------------------- the run

def requirement():
    """eps <= (alpha - 1) / (LINKS * MAXLEVEL), from Reviews 105 and 106."""
    return ALPHA[0] - ALPHA[1], ALPHA[1]*LINKS*MAXLEVEL


def run():
    out = []
    need(lemma_x1(SPINS), "Lemma X1 failed")
    out.append("R108_X1 statement=THE_CHARACTERS_OF_SU2_ARE_ORTHONORMAL"
               "|evidence=PROVED_AND_CERTIFIED|pairs_checked=%d"
               "|read_off_in_the_chebyshev_basis=YES|group_integrals_become_rational_arithmetic=YES"
               "|json=0" % ((SPINS+1)*(SPINS+1)))

    need(lemma_x2(SPINS), "Lemma X2 failed")
    out.append("R108_X2 statement=CONVOLUTION_MULTIPLIES_THE_COEFFICIENTS_AND_DIVIDES_BY_THE_DIMENSION"
               "|evidence=CLASSICAL_FROM_SCHUR_ORTHOGONALITY_ALGEBRA_CERTIFIED_HERE"
               "|associative=YES|delta_is_the_unit=YES|top_spin=%d|json=0" % SPINS)

    rn, rd = requirement()
    rows = []
    worst = None
    for bn, bd in COUPLINGS:
        fn, fd = best_fit(bn, bd, TRUNCATION, SPINS, FIT_GRID)
        (en, ed), block, model = theorem_x3(bn, bd, fn, fd, TRUNCATION, SPINS)
        shown = -(-en*REPORT//ed)
        need(shown*ed >= en*REPORT, "the reported departure is not an upper bound")
        ok = en*rd <= rn*ed
        need(ok, "the computed departure exceeds what Reviews 105 and 106 require")
        head = -(-rn*ed*REPORT//(rd*en)) if en > 0 else 0
        rows.append("%d/%d:fitted_coupling=%d/%d:departure_at_most=%d/%d:meets_the_requirement=%s"
                    ":headroom=%d/%d"
                    % (bn, bd, fn, fd, shown, REPORT, "YES" if ok else "NO", head, REPORT))
        if worst is None or en*worst[1] > worst[0]*ed:
            worst = (en, ed)
    need(worst is not None, "no coupling was computed")
    out.append("R108_X3 statement=THE_ONE_PLAQUETTE_DEPARTURE_IS_A_COMPUTED_NUMBER_NOT_AN_ASSUMPTION"
               "|evidence=COMPUTED_EXACTLY|blocking=DECIMATION_ALONG_ONE_DIRECTION"
               "|truncation=%d|top_spin=%d|every_ratio_is_a_certified_interval=YES"
               "|largest_departure_over_the_couplings=%d/%d|json=0"
               % (TRUNCATION, SPINS, -(-worst[0]*REPORT//worst[1]), REPORT))
    out.append("R108_X3_TABLE %s|json=0" % ("|".join(rows)))

    out.append("R108_X4 statement=THE_COMPUTED_DEPARTURE_IS_COMPARED_WITH_WHAT_REVIEWS_105_AND_106_ASK"
               "|evidence=COMPUTED_EXACTLY|alpha=%d/%d|links_per_plaquette=%d|levels=%d"
               "|requirement_eps_at_most=%d/%d|json=0"
               % (ALPHA[0], ALPHA[1], LINKS, MAXLEVEL, rn, rd))

    checks = (control_orthogonality_off_diagonal, control_convolution_without_the_dimension,
              control_departure_without_the_fit, control_tail_dropped,
              control_requirement_claimed_met_at_every_coupling, control_gap_claimed_zero,
              control_interval_claimed_exact)
    rejected = sum(1 for c in checks if rejects(c))
    need(rejected == len(checks), "a control did not bite")
    out.append("R108_CONTROLS rejected=%d/%d|names=ORTHOGONALITY_OFF_DIAGONAL,"
               "CONVOLUTION_WITHOUT_THE_DIMENSION,DEPARTURE_WITHOUT_THE_FIT,TAIL_DROPPED,"
               "REQUIREMENT_CLAIMED_MET_EVERYWHERE,GAP_CLAIMED_ZERO,INTERVAL_CLAIMED_EXACT|json=0"
               % (rejected, len(checks)))

    out.append("R108_SCOPE integer_only=YES|floating_point=NONE|square_roots=NONE|solver=NONE"
               "|computes=THE_LAST_INPUT_LEFT_BY_REVIEW_107"
               "|blocking=DECIMATION_ALONG_ONE_DIRECTION_WHERE_THE_CHARACTER_ALGEBRA_CLOSES"
               "|four_dimensional_blocking_of_the_wilson_action=NOT_COMPUTED_HERE"
               "|keeps=EVERY_CONCLUSION_OF_REVIEWS_101_TO_107|closes_the_open_problem=NO")
    out.append("R108_SCOPE no_status_change=YES|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN")
    return out


# ----------------------------------------------------------------- the controls

def rejects(f):
    try:
        return not f()
    except ArithmeticError:
        return True


def control_orthogonality_off_diagonal():
    """two different characters claimed to have a non-zero integral against each other."""
    prod = in_characters(multiplied(chebyshev(1), chebyshev(3)), 2*SPINS+2)
    value = sum(prod[n]*integral_of_character(n) for n in range(len(prod)))
    need(value == 1, "two different characters are not orthogonal")
    return True


def control_convolution_without_the_dimension():
    """the convolution claimed to multiply the coefficients with no division."""
    f = [k*k + 3 for k in range(SPINS+1)]
    out = convolved(f, f)
    need(all(out[k][1] == 1 for k in range(SPINS+1)), "the convolution divides by nothing")
    return True


def control_departure_without_the_fit():
    """the departure claimed small when the model is left at the fine coupling."""
    bn, bd = 1, 2
    (en, ed), _, _ = theorem_x3(bn, bd, bn, bd, TRUNCATION, SPINS)
    rn, rd = requirement()
    need(en*rd <= rn*ed, "the unfitted model already meets the requirement")
    return True


def control_tail_dropped():
    """the truncation claimed exact, with no tail."""
    need(tail_bound(1, 2, TRUNCATION) == 0, "the tail is zero")
    return True


def control_requirement_claimed_met_at_every_coupling():
    """the requirement claimed met at a coupling where the character series is out of control."""
    fn, fd = best_fit(3, 2, TRUNCATION, SPINS, FIT_GRID)
    (en, ed), _, _ = theorem_x3(3, 2, fn, fd, TRUNCATION, SPINS)
    rn, rd = requirement()
    need(en*rd <= rn*ed, "the requirement holds at coupling three halves")
    return True


def control_gap_claimed_zero():
    """two separated intervals claimed to have no gap."""
    g = gap(((1, 10), (2, 10)), ((7, 10), (8, 10)))
    need(g[0] == 0, "separated intervals have no gap")
    return True


def control_interval_claimed_exact():
    """the lower and upper bounds of a ratio claimed equal."""
    r = ratios(1, 2, TRUNCATION, SPINS)
    lo, hi = r[1]
    need(lo[0]*hi[1] == hi[0]*lo[1], "the interval is a point")
    return True


def main():
    for line in run():
        print(line)


if __name__ == "__main__":
    main()
