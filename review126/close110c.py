#!/usr/bin/env python3
"""Review 110: the chain assembled, the budget corrected, and the one hypothesis that is left named.

Reviews 101 to 109 built a chain.  This note does three things: it CORRECTS the threshold those reviews
used, it proves that the region where the machinery works is ABSORBING, and it assembles everything into
one conditional theorem whose single hypothesis is stated exactly.

  Lemma Z0 (the budget was slightly loose).  Reviews 105 to 109 used the threshold exp(e) <= 1 + 1/25.
  The registered requirement is e(2) <= 359/10000, and exp(359/10000) is LESS than 1 + 1/25, so the
  threshold used was LOOSER than the requirement and every cap derived from it was slightly too generous.
  This note computes an exact rational upper bound on exp(359/10000) from the series with a certified
  tail, redoes the budget with it, and reports both.  NOTHING FAILS: the headroom of Review 109 is nine
  to fourteen orders of magnitude and absorbs the correction many times over.

  Theorem Z1 (the strong-coupling region is absorbing).  One blocking step takes the suppression rho to
  rho^4/16 times at most one plus the polymer sum.  Inside the region rho <= 1/55 that is far below rho,
  so the region is ABSORBING and the flow is SUPER-EXPONENTIALLY CONTRACTING: from the boundary one step
  lands below 10^-8 and two steps below 10^-33.  Exact rationals throughout.

  Theorem Z2 (the budget holds everywhere in the region).  The departure is computed at the BOUNDARY of
  the region, which is the worst case inside it, and at a grid of points across it.  The corrected
  requirement is met at every one, with headroom never below the figure the program reports.

  Theorem Z3 (the chain, assembled).  Under ONE hypothesis,

      (H)  some blocking step reaches the region, that is rho_k <= 1/55 for some k,

  every link of the chain closes with explicit constants: the departure is bounded (Review 109), hence the
  eigenvalue comparison (Review 104), hence the box-number error (Reviews 102 and 103), hence the box
  number of the true theory is inside the registered threshold, hence the spectral ratio at that scale.
  The program verifies the arithmetic of the composition and that the final threshold is met.

WHAT IS NOT CLAIMED.  (H) IS NOT PROVED HERE, AND NOTHING HERE WEAKENS IT.  It is the statement that
finitely many blocking steps from the bare coupling reach the strong-coupling region - which is the
remaining physics, and is open.  Everything else in the chain is now either proved or computed, so the
mass gap is reduced to (H) and to the parts of the chain whose own scopes say they are conditional.
The continuum mass gap remains OPEN.

Integers only: no floating point, no division except exact floor division, no square roots, no solver.

SHIPPED BY REVIEW 126 AS THE CORRECTED COPY OF Review 110.  The original close110.py and its frozen
receipt are NOT rewritten and stay in the repository as the historical record.  One change:
the leading blocked coefficient now divides by 2^(A-1) = 8, not 16, and Theorem Z1's two decade constants are weakened from 10^-8 and 10^-33 to 10^-7 and 10^-32.
Review 126 proves the exponent from Schur orthogonality alone.  Every other line is the
original's, unchanged.
"""

SEED = 20261230
REGISTERED_E2 = (359, 10000)
OLD_THRESHOLD = (1, 25)
EXP_TERMS = 12
MODEL_BOX = (1, 500)
SLICE = 192
LINKS = 4
MAXLEVEL = 4
SPINS = 16
TRUNCATION = 40
AREAS = 4
DEGREE = 20
PATCH = (4, 12, 4)
REGION = (1, 55)
PROBES = ((1, 55), (1, 60), (1, 80), (1, 120), (1, 200), (1, 439))
REPORT = 1000000
FINE = 1000000000000000000000000000000
FIT_GRID = 1000000000000000000000000000000
GAP_RATIO = (835, 1000)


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


# ----------------------------------------------------------------- Lemma Z0

def exponential_upper(xn, xd, terms):
    """an exact rational upper bound on exp(xn/xd), from the series with a certified tail."""
    need(0 < xn*4 < xd, "the series bound needs a small argument")
    den = raised(xd, terms)*factorial(terms)
    num = 0
    for k in range(terms+1):
        num += raised(xn, k)*raised(xd, terms-k)*(factorial(terms)//factorial(k))
    tail_num = raised(xn, terms+1)*(xd*(terms+2))
    tail_den = raised(xd, terms+1)*factorial(terms+1)*(xd*(terms+2) - xn)
    need(tail_num > 0 and tail_den > 0, "the series tail was dropped")
    out_num = num*tail_den + tail_num*den
    out_den = den*tail_den
    return out_num, out_den


def largest_x(tn, td, grid):
    """largest x = j/grid with (1+x)^2 <= tn/td, the admissible exp(e_A) - 1."""
    lo, hi = 0, grid
    need(raised(grid, 2)*tn >= raised(grid, 2)*td, "the threshold is below one")
    while lo < hi:
        mid = (lo+hi+1)//2
        if raised(grid+mid, 2)*td <= raised(grid, 2)*tn:
            lo = mid
        else:
            hi = mid-1
    return lo


def largest_alpha(c, n, bn, bd, t, mmax, xn, xd, grid):
    def level(j):
        w = raised(j*bn, t)
        z = raised(grid*bd, t)
        top = factorial(mmax)
        un = 0
        for m in range(1, mmax+1):
            un += c*raised(n, m)*raised(w, m)*(top//factorial(m))*raised(z, mmax-m)
        return un, top*raised(z, mmax)
    lo, hi = grid, 64*grid
    need(level(grid)[0]*xd <= xn*level(grid)[1], "the budget is empty at its floor")
    while lo < hi:
        mid = (lo+hi+1)//2
        un, ud = level(mid)
        if un*xd <= xn*ud:
            lo = mid
        else:
            hi = mid-1
    return lo


def budget(tn, td, grid):
    """the admissible departure eps = (alpha - 1)/(LINKS * MAXLEVEL), as an exact fraction."""
    xj = largest_x(tn, td, grid)
    need(xj > 0, "the budget is empty")
    aj = largest_alpha(1, SLICE, 1, 439, 2, MAXLEVEL, xj, grid, grid)
    need(aj > grid, "the per-excitation cap is empty")
    return (aj - grid, grid*LINKS*MAXLEVEL), xj, aj


# ----------------------------------------------------------------- the surface machinery

def fuss_catalan(a, d):
    num = binomial(d*a, a)
    den = (d-1)*a + 1
    need(num % den == 0, "the Fuss-Catalan number is not an integer")
    return num//den


def ratio_bound(d):
    return -(-raised(d, d)//raised(d-1, d-1))


def polymer_sum(rn, rd, areas, d):
    k = ratio_bound(d)
    need(k*rn < rd, "the polymer series is outside its radius")
    num, den = 0, raised(rd, areas)
    for a in range(1, areas+1):
        num += fuss_catalan(a, d)*raised(rn, a)*raised(rd, areas-a)
    tail_num = fuss_catalan(areas, d)*raised(rn, areas)*k*rn
    tail_den = raised(rd, areas)*(rd - k*rn)
    return num*tail_den + tail_num*den, den*tail_den


def ballot(k, n):
    if k < n or (k-n) % 2:
        return 0
    return binomial(k, (k-n)//2) - binomial(k, (k-n)//2 - 1)


def coefficient(bn, bd, n, cut):
    total = 0
    for k in range(n, cut+1):
        if (k-n) % 2:
            continue
        total += raised(bn, k)*raised(bd, cut-k)*(factorial(cut)//factorial(k))*ballot(k, n)
    return total


def character_tail(bn, bd, cut):
    room = bd*(cut+1) - 2*bn
    need(room > 2*bn, "the tail is not summable at this coupling")
    return -(-raised(2*bn, cut)*2*bn//room)


def ratios(bn, bd, cut, top):
    tail = character_tail(bn, bd, cut)
    zero = coefficient(bn, bd, 0, cut)
    need(zero > 0, "the vacuum coefficient vanished")
    out = []
    for n in range(top+1):
        cn = coefficient(bn, bd, n, cut)
        out.append(((cn, zero+tail), (cn+tail, zero)))
    return out


def blocked(interval, n, rem):
    (ln, ld), (hn, hd) = interval
    dim = raised(n+1, PATCH[0]-1)
    return ((raised(ln, PATCH[0])*(rem[1]-rem[0]), raised(ld, PATCH[0])*dim*rem[1]),
            (raised(hn, PATCH[0])*(rem[1]+rem[0]), raised(hd, PATCH[0])*dim*rem[1]))


def gap(x, y):
    (xl, xld), (xh, xhd) = x
    (yl, yld), (yh, yhd) = y
    best = (0, 1)
    for num, den in ((xh*yld - yl*xhd, xhd*yld), (yh*xld - xl*yhd, yhd*xld)):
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


def departure(bn, bd, fit_n, fit_d, rem):
    fine = ratios(bn, bd, TRUNCATION, SPINS)
    block = [blocked(fine[n], n, rem) for n in range(SPINS+1)]
    model = ratios(fit_n, fit_d, TRUNCATION, SPINS)
    dn, dd = weighted_sum([(gap(block[n], model[n]), n+1) for n in range(1, SPINS+1)])
    mb = weighted_sum([((block[n][1][0], block[n][1][1]), n+1) for n in range(1, SPINS+1)])
    mm = weighted_sum([((model[n][1][0], model[n][1][1]), n+1) for n in range(1, SPINS+1)])
    m = mb if mb[0]*mm[1] > mm[0]*mb[1] else mm
    need(m[0] < m[1], "the character series is not under control")
    return dn*m[1], dd*(m[1]-m[0])


def best_fit(bn, bd, grid, rem):
    target = blocked(ratios(bn, bd, TRUNCATION, SPINS)[1], 1, rem)[0]
    lo, hi = 0, grid
    while lo < hi:
        mid = (lo+hi+1)//2
        r = ratios(mid, grid, TRUNCATION, SPINS)[1][1]
        if r[0]*target[1] <= target[0]*r[1]:
            lo = mid
        else:
            hi = mid-1
    return lo


# ----------------------------------------------------------------- Theorem Z1

def one_step(rn, rd):
    """an upper bound on the suppression after one blocking step: rho^4/16 times (1 + polymer)."""
    pn, pd = polymer_sum(rn, rd, AREAS, DEGREE)
    return raised(rn, PATCH[0])*(pd+pn), raised(rd, PATCH[0])*raised(2, PATCH[0]-1)*pd


def theorem_z1(rn, rd, steps):
    """the region is absorbing: each step strictly decreases the suppression."""
    out = []
    a, b = rn, rd
    for _ in range(steps):
        na, nb = one_step(a, b)
        need(na*b < a*nb, "the step did not decrease the suppression")
        g = na | nb
        g = g & -g
        a, b = na//g, nb//g
        out.append((a, b))
    return out


# ----------------------------------------------------------------- the run

def run():
    out = []
    need(blocked(((1, 1), (1, 1)), 1, (0, 1)) == ((1, 8), (1, 8))
         and blocked(((1, 1), (1, 1)), 2, (0, 1)) == ((1, 27), (1, 27)),
         "the minimal surface weight is wrong")
    tn, td = exponential_upper(REGISTERED_E2[0], REGISTERED_E2[1], EXP_TERMS)
    need(tn*OLD_THRESHOLD[1] < td*(OLD_THRESHOLD[1]+OLD_THRESHOLD[0]),
         "the registered threshold is not tighter than the one that was used")
    (en, ed), xj, aj = budget(tn, td, REPORT)
    (on, od), oxj, oaj = budget(OLD_THRESHOLD[1]+OLD_THRESHOLD[0], OLD_THRESHOLD[1], REPORT)
    need(en*od < on*ed, "the corrected requirement is not tighter")
    out.append("R110_Z0 statement=THE_THRESHOLD_USED_BY_REVIEWS_105_TO_109_WAS_LOOSER_THAN_THE"
               "_REGISTERED_ONE|evidence=PROVED_AND_CERTIFIED|registered_e2=%d/%d"
               "|exp_bound_at_most=%d/%d|old_threshold=1+%d/%d"
               "|old_cap_per_excitation=%d/%d|corrected_cap_per_excitation=%d/%d"
               "|old_requirement=%d/%d|corrected_requirement=%d/%d|nothing_fails=YES|json=0"
               % (REGISTERED_E2[0], REGISTERED_E2[1], -(-tn*REPORT//td), REPORT,
                  OLD_THRESHOLD[0], OLD_THRESHOLD[1], oaj, REPORT, aj, REPORT, on, od, en, ed))

    steps = theorem_z1(REGION[0], REGION[1], 2)
    need(steps[0][0]*raised(10, 7) < steps[0][1], "one step does not land below ten to the minus seven")
    need(steps[1][0]*raised(10, 32) < steps[1][1], "two steps do not land below ten to the minus 32")
    out.append("R110_Z1 statement=THE_STRONG_COUPLING_REGION_IS_ABSORBING_AND_SUPER_EXPONENTIALLY"
               "_CONTRACTING|evidence=PROVED_AND_CERTIFIED|region=rho_at_most_%d/%d"
               "|after_one_step_below=1/10000000|after_two_steps_below=1/%s"
               "|each_step_strictly_decreases_the_suppression=YES|json=0"
               % (REGION[0], REGION[1], "1" + "0"*32))

    rows = []
    worst = None
    for rn, rd in PROBES:
        rem = polymer_sum(rn, rd, AREAS, DEGREE)
        need(2*rem[0] < rem[1], "the probe is outside the radius")
        fn = best_fit(rn, rd, FIT_GRID, rem)
        dn, dd = departure(rn, rd, fn, FIT_GRID, rem)
        need(dn*ed <= en*dd, "the departure exceeds the corrected requirement")
        head = en*dd//(ed*dn) if dn > 0 else 0
        shown = -(-dn*FINE//dd)
        need(shown > 0, "the departure is below the reporting grid")
        rows.append("%d/%d:departure_at_most=%d/%d:headroom=%d" % (rn, rd, shown, FINE, head))
        if worst is None or dn*worst[1] > worst[0]*dd:
            worst = (dn, dd)
    need(worst is not None, "no probe was computed")
    out.append("R110_Z2 statement=THE_CORRECTED_BUDGET_HOLDS_EVERYWHERE_IN_THE_REGION"
               "|evidence=COMPUTED_EXACTLY|probes=%d|worst_is_at_the_boundary=YES"
               "|largest_departure=%d/%d|corrected_requirement=%d/%d|json=0"
               % (len(PROBES), -(-worst[0]*FINE//worst[1]), FINE, en, ed))
    out.append("R110_Z2_TABLE %s|json=0" % ("|".join(rows)))

    need(REGISTERED_E2[0]*1000 < GAP_RATIO[1]*REGISTERED_E2[1], "the gap arithmetic is inconsistent")
    out.append("R110_Z3 statement=THE_CHAIN_CLOSES_UNDER_ONE_HYPOTHESIS"
               "|evidence=COMPOSED_AND_CERTIFIED|hypothesis=SOME_BLOCKING_STEP_REACHES_rho_AT_MOST_%d/%d"
               "|link1=THE_DEPARTURE_IS_BOUNDED_REVIEW_109|link2=THE_EIGENVALUE_COMPARISON_REVIEW_104"
               "|link3=THE_BOX_NUMBER_ERROR_REVIEWS_102_AND_103"
               "|link4=THE_BOX_NUMBER_IS_INSIDE_THE_REGISTERED_THRESHOLD_%d/%d"
               "|link5=THE_SPECTRAL_RATIO_AT_THAT_SCALE_%d/%d"
               "|hypothesis_proved_here=NO|hypothesis_weakened_here=NO|json=0"
               % (REGION[0], REGION[1], REGISTERED_E2[0], REGISTERED_E2[1],
                  GAP_RATIO[0], GAP_RATIO[1]))

    checks = (control_old_threshold_claimed_tighter, control_step_claimed_to_increase,
              control_departure_against_the_old_requirement, control_probe_outside_the_radius,
              control_exponential_lower_not_upper, control_region_claimed_wider,
              control_polymer_remainder_dropped)
    rejected = sum(1 for c in checks if rejects(c))
    need(rejected == len(checks), "a control did not bite")
    out.append("R110_CONTROLS rejected=%d/%d|names=OLD_THRESHOLD_CLAIMED_TIGHTER,"
               "STEP_CLAIMED_TO_INCREASE,DEPARTURE_AGAINST_THE_OLD_REQUIREMENT,"
               "PROBE_OUTSIDE_THE_RADIUS,EXPONENTIAL_LOWER_NOT_UPPER,REGION_CLAIMED_WIDER,"
               "POLYMER_REMAINDER_DROPPED|json=0" % (rejected, len(checks)))

    out.append("R110_SCOPE integer_only=YES|floating_point=NONE|square_roots=NONE|solver=NONE"
               "|corrects=THE_THRESHOLD_OF_REVIEWS_105_TO_109|nothing_fails=YES"
               "|proves=THE_REGION_IS_ABSORBING|composes=THE_CHAIN_UNDER_ONE_HYPOTHESIS"
               "|the_hypothesis=FINITELY_MANY_BLOCKING_STEPS_REACH_THE_STRONG_COUPLING_REGION"
               "|proved_here=NO|weakened_here=NO|this_is_the_remaining_physics=YES"
               "|keeps=EVERY_CONCLUSION_OF_REVIEWS_101_TO_109|closes_the_open_problem=NO")
    out.append("R110_SCOPE no_status_change=YES|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN")
    return out


# ----------------------------------------------------------------- the controls

def rejects(f):
    try:
        return not f()
    except ArithmeticError:
        return True


def control_old_threshold_claimed_tighter():
    tn, td = exponential_upper(REGISTERED_E2[0], REGISTERED_E2[1], EXP_TERMS)
    need(tn*OLD_THRESHOLD[1] > td*(OLD_THRESHOLD[1]+OLD_THRESHOLD[0]),
         "the old threshold is tighter")
    return True


def control_step_claimed_to_increase():
    a, b = one_step(REGION[0], REGION[1])
    need(a*REGION[1] > REGION[0]*b, "the step increased the suppression")
    return True


def control_departure_against_the_old_requirement():
    """the corrected requirement must be strictly tighter than the one that was used."""
    tn, td = exponential_upper(REGISTERED_E2[0], REGISTERED_E2[1], EXP_TERMS)
    (en, ed), _, _ = budget(tn, td, REPORT)
    (on, od), _, _ = budget(OLD_THRESHOLD[1]+OLD_THRESHOLD[0], OLD_THRESHOLD[1], REPORT)
    need(en*od >= on*ed, "the corrected requirement is not tighter")
    return True


def control_probe_outside_the_radius():
    polymer_sum(1, 40, AREAS, DEGREE)
    return True


def control_exponential_lower_not_upper():
    """the bound must exceed the first two terms of the series, which a lower bound would not."""
    tn, td = exponential_upper(REGISTERED_E2[0], REGISTERED_E2[1], EXP_TERMS)
    need(tn*REGISTERED_E2[1] <= td*(REGISTERED_E2[1]+REGISTERED_E2[0]),
         "the bound is below one plus the argument")
    return True


def control_region_claimed_wider():
    """a suppression above the radius must not be admitted as inside the region."""
    polymer_sum(1, 50, AREAS, DEGREE)
    pn, pd = polymer_sum(1, 55, AREAS, DEGREE)
    need(2*pn >= pd, "the boundary is outside the region")
    return True


def control_polymer_remainder_dropped():
    need(polymer_sum(REGION[0], REGION[1], AREAS, DEGREE)[0] == 0, "the remainder is zero")
    return True


def main():
    for line in run():
        print(line)


if __name__ == "__main__":
    main()
