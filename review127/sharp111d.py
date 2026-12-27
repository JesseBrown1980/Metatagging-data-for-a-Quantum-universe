#!/usr/bin/env python3
"""Review 111: the blocking carried to b = 3, and two routes to a better radius closed off.

Review 109 computed the departure for a blocking of side TWO.  The rest of the atlas - YM4-27S, YM4-22
and the VOL14 family - is built on side THREE, so that computation could not attach to the node its own
chain points at.  This carries it to b = 3.  It also tries twice to widen the region where the surface sum
converges, and REPORTS BOTH ATTEMPTS AS FAILURES, because that is what they are.

  Lemma B1 (the first route is closed).  A connected surface of area A was going to be given a factor one
  half for each of its A - 1 shared links, from the orthogonality of characters, which would have HALVED
  the expansion parameter and DOUBLED the radius.  IT IS FALSE.  In four dimensions a link lies in six
  plaquettes, so five of them can meet along ONE link: the least number of shared links in a connected
  animal is ONE at every area up to five, not A - 1.  Certified by complete enumeration.

  Lemma B2 (the second route is closed too).  The connected animals of area one to five containing a fixed
  plaquette number 1, 20, 458, 11132 and 280175, against Fuss-Catalan bounds of 1, 20, 590, 20540 and
  784245.  The measured growth is about twenty-five and the provable bound is FIFTY-FOUR, so there is a
  factor of about two of slack in the radius - AND IT CANNOT BE TAKEN.  Putting the exact counts into the
  sum tightens it by up to a factor of two at the boundary but moves the radius by 0.2 per cent, because
  the radius is set by the TAIL, and the tail needs a provable growth constant, which the measured ratios
  are not: they are lower bounds on the limit, not upper bounds.

  Theorem B3 (the blocking at b = 3).  The minimal surface spanning a blocked plaquette of side three is
  the flat three-by-three patch: NINE plaquettes, twenty-four links, TWELVE internal links, so the leading
  blocked coefficient is rho^9/(n+1)^8 where side two gave rho^4/(n+1)^3.  The departure is recomputed,
  with the exact counts of Lemma B2 in the remainder, and is far smaller than at side two.

  Corollary B4 (the window, measured).  The criterion reaches a bare coupling of about 185 ten-thousandths.
  The physical point is beta = 23/10, where the suppression is ABOVE ONE and there is no suppression at
  all.  The two are a factor of about one hundred and twenty apart.  That is the window, and nothing here
  narrows it.

WHAT IS NOT CLAIMED.  THE RADIUS IS UNCHANGED.  Both attempts to widen it failed, and they are recorded
rather than buried.  The b = 3 computation closes a convention mismatch; it does not advance the open
question.  The continuum mass gap remains OPEN.

Integers only: no floating point, no division except exact floor division, no square roots, no solver.

SHIPPED BY REVIEW 127, REPLACING THE COPY SHIPPED BY REVIEW 126 (sharp111c.py).  That copy computed with
the right exponent but still PRINTED the superseded formula rho^9/(n+1)^12 in its receipt.  Changed from
the original sharp111.py: the exponent, now the area minus one; the self-test that pinned the wrong
values; the printed formula; and this text.  No computed number differs from sharp111c.py.
"""

SEED = 20261231
SIDE = 6
DIM = 4
AREAS = 5
DEGREE = 20
PATCH3 = (9, 24, 12)
PATCH2 = (4, 12, 4)
EXACT = (0, 1, 20, 458, 11132, 280175)
SPINS = 16
TRUNCATION = 40
PROBES = ((1, 60), (1, 80), (1, 120), (1, 200), (1, 439), (1, 1000))
FINE = 10**60
FIT_GRID = 10**60
REPORT = 1000000
REQUIREMENT = (3244683, 16000000)
PHYSICAL = (23, 10)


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


def fuss_catalan(a, d):
    num = binomial(d*a, a)
    den = (d-1)*a + 1
    need(num % den == 0, "the Fuss-Catalan number is not an integer")
    return num//den


def ratio_bound(d):
    return -(-raised(d, d)//raised(d-1, d-1))


# ----------------------------------------------------------------- the lattice

def step(p, d, side):
    q = list(p)
    q[d] = (q[d]+1) % side
    return tuple(q)


def lattice(side):
    out = []
    for x in range(side):
        for y in range(side):
            for z in range(side):
                for w in range(side):
                    s = (x, y, z, w)
                    for d1 in range(DIM):
                        for d2 in range(d1+1, DIM):
                            out.append(frozenset([(s, d1), (step(s, d1, side), d2),
                                                  (step(s, d2, side), d1), (s, d2)]))
    return out


def by_link(plaquettes):
    out = {}
    for i, p in enumerate(plaquettes):
        for l in p:
            out.setdefault(l, []).append(i)
    return out


def patch(side, b):
    out = []
    for a in range(b):
        for c in range(b):
            base = (a, c, 0, 0)
            out.append(frozenset([(base, 0), (step(base, 0, side), 1),
                                  (step(base, 1, side), 0), (base, 1)]))
    return out


def geometry(plaques):
    seen = {}
    for p in plaques:
        for l in p:
            seen[l] = seen.get(l, 0) + 1
    return len(plaques), len(seen), sum(1 for v in seen.values() if v > 1)


# ----------------------------------------------------------------- Lemmas B1 and B2

def shared_links(plaquettes, shape):
    c = {}
    for i in shape:
        for l in plaquettes[i]:
            c[l] = c.get(l, 0) + 1
    return sum(1 for v in c.values() if v > 1)


def animals(plaquettes, index, root, areas):
    """every connected set of plaquettes of area up to `areas` containing `root`, with the least
    number of shared links seen at each area."""
    counts = [0]*(areas+1)
    least = [0]*(areas+1)
    counts[1], least[1] = 1, 0
    frontier = {frozenset([root])}
    for a in range(2, areas+1):
        nxt = set()
        for shape in frontier:
            touch = set()
            for i in shape:
                for l in plaquettes[i]:
                    touch.update(index[l])
            for j in touch - shape:
                nxt.add(shape | frozenset([j]))
        counts[a] = len(nxt)
        least[a] = min(shared_links(plaquettes, s) for s in nxt)
        frontier = nxt
    return counts, least


def lemma_b1_b2(side, areas):
    plaquettes = lattice(side)
    index = by_link(plaquettes)
    need(set(len(v) for v in index.values()) == {6}, "a link is not in exactly six plaquettes")
    counts, least = animals(plaquettes, index, 0, areas)
    for a in range(1, areas+1):
        need(counts[a] == EXACT[a], "an animal count moved")
        need(counts[a] <= fuss_catalan(a, DEGREE), "an animal count is above its bound")
    for a in range(2, areas+1):
        need(least[a] == 1, "the least number of shared links is not one")
        need(least[a] < a-1 or a == 2, "the shared-link route is not refuted at this area")
    return counts, least


# ----------------------------------------------------------------- the polymer sum

def polymer_sum(rn, rd, areas, d, exact):
    k = ratio_bound(d)
    need(k*rn < rd, "the polymer series is outside its radius")
    num, den = 0, raised(rd, areas)
    for a in range(1, areas+1):
        c = EXACT[a] if exact else fuss_catalan(a, d)
        num += c*raised(rn, a)*raised(rd, areas-a)
    top = EXACT[areas] if exact else fuss_catalan(areas, d)
    tail_num = top*raised(rn, areas)*k*rn
    tail_den = raised(rd, areas)*(rd - k*rn)
    return num*tail_den + tail_num*den, den*tail_den


def radius(exact, areas, d, grid):
    lo, hi, best = 1, grid-1, 0
    while lo <= hi:
        mid = (lo+hi)//2
        try:
            n, dd = polymer_sum(mid, grid, areas, d, exact)
            ok = 2*n < dd
        except ArithmeticError:
            ok = False
        if ok:
            best = mid
            lo = mid+1
        else:
            hi = mid-1
    return best


# ----------------------------------------------------------------- the departure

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


def blocked(interval, n, rem, patch_shape):
    (ln, ld), (hn, hd) = interval
    dim = raised(n+1, patch_shape[0]-1)
    area = patch_shape[0]
    return ((raised(ln, area)*(rem[1]-rem[0]), raised(ld, area)*dim*rem[1]),
            (raised(hn, area)*(rem[1]+rem[0]), raised(hd, area)*dim*rem[1]))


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


def departure(bn, bd, fit_n, fit_d, rem, shape):
    fine = ratios(bn, bd, TRUNCATION, SPINS)
    block = [blocked(fine[n], n, rem, shape) for n in range(SPINS+1)]
    model = ratios(fit_n, fit_d, TRUNCATION, SPINS)
    dn, dd = weighted_sum([(gap(block[n], model[n]), n+1) for n in range(1, SPINS+1)])
    mb = weighted_sum([((block[n][1][0], block[n][1][1]), n+1) for n in range(1, SPINS+1)])
    mm = weighted_sum([((model[n][1][0], model[n][1][1]), n+1) for n in range(1, SPINS+1)])
    m = mb if mb[0]*mm[1] > mm[0]*mb[1] else mm
    need(m[0] < m[1], "the character series is not under control")
    return dn*m[1], dd*(m[1]-m[0])


def best_fit(bn, bd, grid, rem, shape):
    target = blocked(ratios(bn, bd, TRUNCATION, SPINS)[1], 1, rem, shape)[0]
    lo, hi = 0, grid
    while lo < hi:
        mid = (lo+hi+1)//2
        r = ratios(mid, grid, TRUNCATION, SPINS)[1][1]
        if r[0]*target[1] <= target[0]*r[1]:
            lo = mid
        else:
            hi = mid-1
    return lo


# ----------------------------------------------------------------- the run

def run():
    out = []
    need(blocked(((1, 1), (1, 1)), 1, (0, 1), PATCH3) == ((1, 256), (1, 256))
         and blocked(((1, 1), (1, 1)), 2, (0, 1), PATCH3) == ((1, 6561), (1, 6561))
         and blocked(((1, 1), (1, 1)), 1, (0, 1), PATCH2) == ((1, 8), (1, 8))
         and blocked(((1, 2), (1, 2)), 1, (0, 1), PATCH3) == ((1, 131072), (1, 131072)),
         "the minimal surface weight is wrong")
    counts, least = lemma_b1_b2(SIDE, AREAS)
    out.append("R111_B1 statement=THE_SHARED_LINK_ROUTE_TO_A_WIDER_RADIUS_IS_FALSE"
               "|evidence=REFUTED_BY_COMPLETE_ENUMERATION"
               "|a_link_lies_in_six_plaquettes_so_five_can_meet_along_one=YES"
               "|least_shared_links_by_area=%s|wanted_A_minus_one=%s"
               "|expansion_parameter_unchanged=YES|radius_unchanged=YES|json=0"
               % (",".join(str(least[a]) for a in range(1, AREAS+1)),
                  ",".join(str(a-1) for a in range(1, AREAS+1))))

    fcs = [fuss_catalan(a, DEGREE) for a in range(1, AREAS+1)]
    r_fc = radius(False, AREAS, DEGREE, REPORT)
    r_ex = radius(True, AREAS, DEGREE, REPORT)
    need(r_ex >= r_fc, "the exact counts made the radius worse")
    need((r_ex - r_fc)*100 < r_fc, "the exact counts moved the radius by more than one per cent")
    out.append("R111_B2 statement=THE_EXACT_COUNTS_TIGHTEN_THE_SUM_BUT_NOT_THE_RADIUS"
               "|evidence=COMPUTED_EXACTLY|areas=1,2,3,4,5|exact=%s|fuss_catalan=%s"
               "|measured_growth_about=25|provable_growth_bound=%d"
               "|radius_with_bounds=%d/%d|radius_with_exact_counts=%d/%d"
               "|radius_gain=UNDER_ONE_PER_CENT"
               "|the_slack_cannot_be_taken_because=MEASURED_RATIOS_ARE_LOWER_BOUNDS_NOT_UPPER|json=0"
               % (",".join(str(EXACT[a]) for a in range(1, AREAS+1)),
                  ",".join(str(x) for x in fcs), ratio_bound(DEGREE),
                  r_fc, REPORT, r_ex, REPORT))

    g3 = geometry(patch(SIDE, 3))
    g2 = geometry(patch(SIDE, 2))
    need(g3 == PATCH3 and g2 == PATCH2, "the patch geometry is wrong")
    rows = []
    worst = None
    for rn, rd in PROBES:
        rem = polymer_sum(rn, rd, AREAS, DEGREE, True)
        need(2*rem[0] < rem[1], "the probe is outside the radius")
        fn = best_fit(rn, rd, FIT_GRID, rem, PATCH3)
        dn, dd = departure(rn, rd, fn, FIT_GRID, rem, PATCH3)
        need(dn*REQUIREMENT[1] <= REQUIREMENT[0]*dd, "the departure exceeds the requirement")
        shown = -(-dn*FINE//dd)
        need(shown > 0, "the departure is below the reporting grid")
        head = REQUIREMENT[0]*dd//(REQUIREMENT[1]*dn) if dn > 0 else 0
        rows.append("%d/%d:departure_at_most=%d/%d:headroom=%d" % (rn, rd, shown, FINE, head))
        if worst is None or dn*worst[1] > worst[0]*dd:
            worst = (dn, dd)
    need(worst is not None, "no probe was computed")
    out.append("R111_B3 statement=THE_BLOCKING_IS_CARRIED_TO_SIDE_THREE"
               "|evidence=COMPUTED_EXACTLY|minimal_surface_plaquettes=%d|links=%d|internal_links=%d"
               "|leading_coefficient=rho^%d_over_(n+1)^%d|side_two_was=rho^%d_over_(n+1)^%d"
               "|requirement=%d/%d|met_at_every_probe=YES|probes=%d|json=0"
               % (g3[0], g3[1], g3[2], PATCH3[0], PATCH3[0]-1, PATCH2[0], PATCH2[0]-1,
                  REQUIREMENT[0], REQUIREMENT[1], len(PROBES)))
    out.append("R111_B3_TABLE %s|json=0" % ("|".join(rows)))

    phys = ratios(PHYSICAL[0], PHYSICAL[1], TRUNCATION, SPINS)[1][0]
    need(phys[0] > phys[1], "the suppression at the physical point is not above one")
    shown_phys = phys[0]*REPORT//phys[1]
    need(shown_phys*phys[1] <= phys[0]*REPORT, "the reported suppression is not a lower bound")
    out.append("R111_B4 statement=THE_WINDOW_BETWEEN_THE_CRITERION_AND_THE_PHYSICAL_POINT"
               "|evidence=COMPUTED_EXACTLY|criterion_reaches_coupling=%d/%d"
               "|physical_coupling=%d/%d|suppression_there_is_at_least=%d/%d"
               "|suppression_there_exceeds_one=YES|ratio_of_couplings_about=%d"
               "|narrowed_by_this_review=NOTHING|json=0"
               % (r_ex, REPORT, PHYSICAL[0], PHYSICAL[1], shown_phys, REPORT,
                  PHYSICAL[0]*REPORT//(PHYSICAL[1]*r_ex)))

    checks = (control_shared_links_claimed_A_minus_one, control_animal_count_moved,
              control_radius_claimed_doubled, control_patch_claimed_side_two,
              control_probe_outside_the_radius, control_departure_against_side_two,
              control_suppression_claimed_below_one)
    rejected = sum(1 for c in checks if rejects(c))
    need(rejected == len(checks), "a control did not bite")
    out.append("R111_CONTROLS rejected=%d/%d|names=SHARED_LINKS_CLAIMED_A_MINUS_ONE,"
               "ANIMAL_COUNT_MOVED,RADIUS_CLAIMED_DOUBLED,PATCH_CLAIMED_SIDE_TWO,"
               "PROBE_OUTSIDE_THE_RADIUS,DEPARTURE_AGAINST_SIDE_TWO,"
               "SUPPRESSION_CLAIMED_BELOW_ONE|json=0" % (rejected, len(checks)))

    out.append("R111_SCOPE integer_only=YES|floating_point=NONE|square_roots=NONE|solver=NONE"
               "|carries=THE_BLOCKING_OF_REVIEW_109_TO_SIDE_THREE_THE_CONVENTION_OF_THE_ATLAS"
               "|two_routes_to_a_wider_radius=BOTH_CLOSED_AND_RECORDED|radius=UNCHANGED"
               "|advances_the_open_question=NO"
               "|keeps=EVERY_CONCLUSION_OF_REVIEWS_101_TO_110|closes_the_open_problem=NO")
    out.append("R111_SCOPE no_status_change=YES|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN")
    return out


# ----------------------------------------------------------------- the controls

def rejects(f):
    try:
        return not f()
    except ArithmeticError:
        return True


def control_shared_links_claimed_A_minus_one():
    plaquettes = lattice(4)
    index = by_link(plaquettes)
    _, least = animals(plaquettes, index, 0, 4)
    need(all(least[a] == a-1 for a in range(2, 5)), "the shared links are A minus one")
    return True


def control_animal_count_moved():
    plaquettes = lattice(4)
    index = by_link(plaquettes)
    counts, _ = animals(plaquettes, index, 0, 3)
    need(counts[3] == EXACT[3] + 1, "the animal count moved")
    return True


def control_radius_claimed_doubled():
    need(radius(True, AREAS, DEGREE, REPORT) >= 2*radius(False, AREAS, DEGREE, REPORT),
         "the exact counts doubled the radius")
    return True


def control_patch_claimed_side_two():
    need(geometry(patch(SIDE, 3)) == PATCH2, "the side-three patch is the side-two one")
    return True


def control_probe_outside_the_radius():
    polymer_sum(1, 40, AREAS, DEGREE, True)
    return True


def control_departure_against_side_two():
    """the side-three departure must be strictly smaller than the side-two one at the same probe."""
    rn, rd = 1, 120
    rem = polymer_sum(rn, rd, AREAS, DEGREE, True)
    f3 = best_fit(rn, rd, FIT_GRID, rem, PATCH3)
    d3 = departure(rn, rd, f3, FIT_GRID, rem, PATCH3)
    f2 = best_fit(rn, rd, FIT_GRID, rem, PATCH2)
    d2 = departure(rn, rd, f2, FIT_GRID, rem, PATCH2)
    need(d3[0]*d2[1] >= d2[0]*d3[1], "side three is not smaller than side two")
    return True


def control_suppression_claimed_below_one():
    phys = ratios(PHYSICAL[0], PHYSICAL[1], TRUNCATION, SPINS)[1][0]
    need(phys[0] < phys[1], "the suppression at the physical point is below one")
    return True


def main():
    for line in run():
        print(line)


if __name__ == "__main__":
    main()
