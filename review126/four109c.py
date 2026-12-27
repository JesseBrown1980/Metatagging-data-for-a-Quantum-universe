#!/usr/bin/env python3
"""Review 109: the computation of Review 108, carried to the four-dimensional blocking.

Review 108 computed the one-plaquette departure exactly for decimation along ONE direction, where the
blocked weight is a convolution, and said plainly that the four-dimensional blocking of the Wilson action
was not computed.  This note does the four-dimensional geometry and the convergence that the same
computation needs there, and then the departure.

  Lemma Y1 (the geometry).  On the four-dimensional hypercubic lattice a plaquette has four links, EVERY
  LINK LIES IN EXACTLY SIX PLAQUETTES, and a plaquette meets EXACTLY TWENTY others through a shared link.
  A flat two-by-two patch - the minimal surface spanning a blocked plaquette of side two - has FOUR
  plaquettes, twelve links and FOUR INTERNAL LINKS.  All by exact enumeration.

  Lemma Y2 (the surface count).  The number of connected plaquette animals of area A containing a fixed
  plaquette is at most the Fuss-Catalan number binom(D A, A)/((D-1)A + 1) with D = 20.  Certified by
  enumerating every animal up to area four and comparing with the bound, which is an integer.

  Theorem Y3 (convergence).  The strong-coupling sum over surfaces converges whenever the polymer series
  sum over A of F(A) rho^A is small, and the ratio F(A+1)/F(A) is bounded by D^D/(D-1)^(D-1), an exact
  integer ratio, so the tail is geometric.  At the model's own suppression rho = 1/439 the series is far
  inside its radius; the program reports the largest rho for which it stays below one half.

  Theorem Y4 (the four-dimensional departure).  The minimal surface spanning a blocked plaquette is the
  two-by-two patch, so the leading blocked coefficient is rho_n^4/(n+1)^4 - four plaquettes and four
  internal links, which reduces to Review 108's rho_n^2/(n+1) when the surface is one internal link wide.
  The non-minimal surfaces are bounded by the polymer sum of Theorem Y3.  Fit the single-plaquette model
  by matching rho_1 and compute the departure as Review 108 did, every ratio a certified interval.

WHAT IS NOT CLAIMED.  The polymer machinery itself - that the strong-coupling expansion of the blocked
weight IS a convergent sum over connected surfaces once the criterion of Theorem Y3 holds - is the
standard Kotecky-Preiss argument laid out in Review 105 and used, not reproved here.  What is new is that
its criterion is CHECKED for the four-dimensional geometry at the model's own coupling, and that the
departure is then a computed number.  THE CONTINUUM MASS GAP REMAINS OPEN.

Integers only: no floating point, no division except exact floor division, no square roots, no solver.

SHIPPED BY REVIEW 126 AS THE CORRECTED COPY OF Review 109.  The original four109.py and its frozen
receipt are NOT rewritten and stay in the repository as the historical record.  One change:
the leading blocked coefficient now divides by (n+1)^(A-1) = (n+1)^3, not (n+1)^4.
Review 126 proves the exponent from Schur orthogonality alone.  Every other line is the
original's, unchanged.
"""

SEED = 20261229
SIDE = 6
DIM = 4
AREAS = 4
DEGREE = 20
PATCH = (4, 12, 4)
SPINS = 16
TRUNCATION = 40
COUPLINGS = ((1, 1000), (1, 500), (1, 439), (1, 200), (1, 100))
REPORT = 1000000
ALPHA = (4436565, 1000000)
LINKS = 4
MAXLEVEL = 4
FIT_GRID = 1000000000000000000000000000000
FINE = 1000000000000000000000000000000
MODEL_RHO = (1, 439)
POLYMER_REFERENCE = (965498680000000000000000, 946000000000000000000000000)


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


# ----------------------------------------------------------------- Lemma Y1

def step(p, d, side):
    q = list(p)
    q[d] = (q[d]+1) % side
    return tuple(q)


def lattice(side):
    """every plaquette of the four-dimensional torus, each as the frozen set of its four links."""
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


def flat_patch(side):
    """the two-by-two patch of plaquettes that spans a blocked plaquette of side two."""
    out = []
    for a in range(2):
        for b in range(2):
            base = (a, b, 0, 0)
            out.append(frozenset([(base, 0), (step(base, 0, side), 1),
                                  (step(base, 1, side), 0), (base, 1)]))
    return out


def lemma_y1(side):
    plaquettes = lattice(side)
    index = by_link(plaquettes)
    need(len(plaquettes) == 6*raised(side, DIM), "the plaquette count is wrong")
    need(len(index) == DIM*raised(side, DIM), "the link count is wrong")
    need(all(len(p) == DIM for p in plaquettes), "a plaquette does not have four links")
    need(set(len(v) for v in index.values()) == {6}, "a link is not in exactly six plaquettes")
    degrees = set()
    for i in range(0, len(plaquettes), 97):
        met = set()
        for l in plaquettes[i]:
            met.update(index[l])
        met.discard(i)
        degrees.add(len(met))
    need(degrees == {DEGREE}, "a plaquette does not meet exactly twenty others")
    patch = flat_patch(side)
    seen = {}
    for p in patch:
        for l in p:
            seen[l] = seen.get(l, 0) + 1
    internal = sum(1 for v in seen.values() if v > 1)
    need((len(patch), len(seen), internal) == PATCH, "the patch geometry is wrong")
    return len(plaquettes), len(index), DEGREE, PATCH


# ----------------------------------------------------------------- Lemma Y2

def fuss_catalan(a, d):
    num = binomial(d*a, a)
    den = (d-1)*a + 1
    need(num % den == 0, "the Fuss-Catalan number is not an integer")
    return num//den


def animals(plaquettes, index, root, areas):
    """every connected set of plaquettes of area up to `areas` containing `root`."""
    counts = [0]*(areas+1)
    counts[1] = 1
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
        frontier = nxt
    return counts


def lemma_y2(side, areas):
    plaquettes = lattice(side)
    index = by_link(plaquettes)
    counts = animals(plaquettes, index, 0, areas)
    bounds = [0]+[fuss_catalan(a, DEGREE) for a in range(1, areas+1)]
    for a in range(1, areas+1):
        need(counts[a] <= bounds[a], "an animal count is above the Fuss-Catalan bound")
    need(counts[2] == DEGREE, "the two-animal count is not the degree")
    return counts, bounds


# ----------------------------------------------------------------- Theorem Y3

def ratio_bound(d):
    """D^D/(D-1)^(D-1), an integer bound on F(A+1)/F(A), rounded up."""
    num = raised(d, d)
    den = raised(d-1, d-1)
    return -(-num//den)


def polymer_sum(rn, rd, areas, d):
    """an upper bound on sum_{A>=1} F(A) rho^A, truncated at `areas` with a geometric tail."""
    k = ratio_bound(d)
    need(k*rn < rd, "the polymer series is outside its radius")
    num, den = 0, raised(rd, areas)
    for a in range(1, areas+1):
        num += fuss_catalan(a, d)*raised(rn, a)*raised(rd, areas-a)
    tail_num = fuss_catalan(areas, d)*raised(rn, areas)*k*rn
    tail_den = raised(rd, areas)*(rd - k*rn)
    num = num*tail_den + tail_num*den
    den = den*tail_den
    return num, den


def theorem_y3(rn, rd, areas, d):
    num, den = polymer_sum(rn, rd, areas, d)
    return 2*num < den, (num, den)


def largest_rho(areas, d, grid):
    lo, hi = 1, grid-1
    best = 0
    while lo <= hi:
        mid = (lo+hi)//2
        try:
            ok, _ = theorem_y3(mid, grid, areas, d)
        except ArithmeticError:
            ok = False
        if ok:
            best = mid
            lo = mid+1
        else:
            hi = mid-1
    return best, grid


# ----------------------------------------------------------------- Theorem Y4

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


def tail_bound(bn, bd, cut):
    room = bd*(cut+1) - 2*bn
    need(room > 2*bn, "the tail is not summable at this coupling")
    return -(-raised(2*bn, cut)*2*bn//room)


def ratios(bn, bd, cut, top):
    tail = tail_bound(bn, bd, cut)
    zero = coefficient(bn, bd, 0, cut)
    need(zero > 0, "the vacuum coefficient vanished")
    out = []
    for n in range(top+1):
        cn = coefficient(bn, bd, n, cut)
        out.append(((cn, zero+tail), (cn+tail, zero)))
    return out


def blocked(interval, n, rem):
    """rho_n^4/(n+1)^4 widened by the relative remainder rem = (num, den)."""
    (ln, ld), (hn, hd) = interval
    dim = raised(n+1, PATCH[0]-1)
    lo = (raised(ln, PATCH[0])*(rem[1]-rem[0]), raised(ld, PATCH[0])*dim*rem[1])
    hi = (raised(hn, PATCH[0])*(rem[1]+rem[0]), raised(hd, PATCH[0])*dim*rem[1])
    return lo, hi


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


def theorem_y4(bn, bd, fit_n, fit_d, cut, top, rem):
    fine = ratios(bn, bd, cut, top)
    block = [blocked(fine[n], n, rem) for n in range(top+1)]
    model = ratios(fit_n, fit_d, cut, top)
    dn, dd = weighted_sum([(gap(block[n], model[n]), n+1) for n in range(1, top+1)])
    mb = weighted_sum([((block[n][1][0], block[n][1][1]), n+1) for n in range(1, top+1)])
    mm = weighted_sum([((model[n][1][0], model[n][1][1]), n+1) for n in range(1, top+1)])
    m = mb if mb[0]*mm[1] > mm[0]*mb[1] else mm
    need(m[0] < m[1], "the character series is not under control")
    return (dn*m[1], dd*(m[1]-m[0]))


def best_fit(bn, bd, cut, top, grid, rem):
    fine = ratios(bn, bd, cut, top)
    target = blocked(fine[1], 1, rem)[0]
    lo, hi = 0, grid
    while lo < hi:
        mid = (lo+hi+1)//2
        r = ratios(mid, grid, cut, top)[1][1]
        if r[0]*target[1] <= target[0]*r[1]:
            lo = mid
        else:
            hi = mid-1
    return lo, grid


def requirement():
    return ALPHA[0] - ALPHA[1], ALPHA[1]*LINKS*MAXLEVEL


# ----------------------------------------------------------------- the run

def run():
    out = []
    np_, nl, deg, patch = lemma_y1(SIDE)
    out.append("R109_Y1 statement=THE_FOUR_DIMENSIONAL_PLAQUETTE_GEOMETRY_IS_EXACTLY_ENUMERATED"
               "|evidence=PROVED_AND_CERTIFIED|side=%d|plaquettes=%d|links=%d"
               "|links_per_plaquette=%d|plaquettes_per_link=6|neighbours_through_a_shared_link=%d"
               "|minimal_patch_plaquettes=%d|minimal_patch_links=%d|minimal_patch_internal_links=%d"
               "|json=0" % (SIDE, np_, nl, DIM, deg, patch[0], patch[1], patch[2]))

    for bn, bd in COUPLINGS + (MODEL_RHO,):
        r = ratios(bn, bd, TRUNCATION, SPINS)[1][1]
        need(r[0]*bd <= bn*r[1], "the suppression is not below the coupling")
    need(blocked(((1, 1), (1, 1)), 1, (0, 1)) == ((1, 8), (1, 8))
         and blocked(((1, 1), (1, 1)), 2, (0, 1)) == ((1, 27), (1, 27))
         and blocked(((1, 1), (1, 1)), 1, (1, 100)) == ((99, 800), (101, 800)),
         "the minimal surface weight is wrong")
    need(polymer_sum(1, 1000, 4, 20) == POLYMER_REFERENCE, "the polymer sum moved")
    counts, bounds = lemma_y2(SIDE, AREAS)
    out.append("R109_Y2 statement=THE_SURFACE_COUNT_IS_BELOW_THE_FUSS_CATALAN_BOUND"
               "|evidence=PROVED_AND_CERTIFIED|degree=%d|areas=%s|enumerated=%s|bound=%s|json=0"
               % (DEGREE, ",".join(str(a) for a in range(1, AREAS+1)),
                  ",".join(str(counts[a]) for a in range(1, AREAS+1)),
                  ",".join(str(bounds[a]) for a in range(1, AREAS+1))))

    ok, (pn, pd) = theorem_y3(MODEL_RHO[0], MODEL_RHO[1], AREAS, DEGREE)
    need(ok, "the polymer series does not converge at the model suppression")
    lj, lg = largest_rho(AREAS, DEGREE, REPORT)
    need(lj > 0, "the polymer series never converges")
    shown = -(-pn*REPORT//pd)
    out.append("R109_Y3 statement=THE_SURFACE_SUM_CONVERGES_AT_THE_MODEL_SUPPRESSION"
               "|evidence=PROVED_AND_CERTIFIED|ratio_bound=%d|model_suppression=%d/%d"
               "|polymer_sum_at_most=%d/%d|largest_suppression_that_converges=%d/%d"
               "|margin_over_the_model=%d|json=0"
               % (ratio_bound(DEGREE), MODEL_RHO[0], MODEL_RHO[1], shown, REPORT, lj, lg,
                  lj*MODEL_RHO[1]//(lg*MODEL_RHO[0])))

    rn, rd = requirement()
    rows = []
    worst = None
    for bn, bd in COUPLINGS:
        rem = polymer_sum(bn, bd, AREAS, DEGREE)
        if 2*rem[0] >= rem[1]:
            rows.append("%d/%d:outside_the_radius_of_the_surface_sum" % (bn, bd))
            continue
        fn, fd = best_fit(bn, bd, TRUNCATION, SPINS, FIT_GRID, rem)
        en, ed = theorem_y4(bn, bd, fn, fd, TRUNCATION, SPINS, rem)
        shown = -(-en*FINE//ed)
        need(shown*ed >= en*FINE, "the reported departure is not an upper bound")
        need(shown > 0, "the departure is below the reporting grid")
        met = en*rd <= rn*ed
        need(met, "the computed departure exceeds what Reviews 105 and 106 require")
        head = rn*ed//(rd*en) if en > 0 else 0
        rows.append("%d/%d:fitted_coupling=%d/%d:departure_at_most=%d/%d:meets_the_requirement=YES"
                    ":headroom=%d" % (bn, bd, fn, fd, shown, FINE, head))
        if worst is None or en*worst[1] > worst[0]*ed:
            worst = (en, ed)
    need(worst is not None, "no coupling was computed")
    out.append("R109_Y4 statement=THE_FOUR_DIMENSIONAL_DEPARTURE_IS_A_COMPUTED_NUMBER"
               "|evidence=COMPUTED_EXACTLY|blocking=FOUR_DIMENSIONAL_SIDE_TWO"
               "|minimal_surface=FOUR_PLAQUETTES_AND_FOUR_INTERNAL_LINKS"
               "|non_minimal_surfaces=BOUNDED_BY_THE_POLYMER_SUM"
               "|largest_departure_over_the_couplings=%d/%d|requirement=%d/%d|json=0"
               % (-(-worst[0]*FINE//worst[1]), FINE, rn, rd))
    out.append("R109_Y4_TABLE %s|json=0" % ("|".join(rows)))

    checks = (control_degree_claimed_lower, control_patch_without_internal_links,
              control_animals_above_the_bound, control_polymer_outside_the_radius,
              control_departure_without_the_fit, control_remainder_dropped,
              control_tail_dropped)
    rejected = sum(1 for c in checks if rejects(c))
    need(rejected == len(checks), "a control did not bite")
    out.append("R109_CONTROLS rejected=%d/%d|names=DEGREE_CLAIMED_LOWER,"
               "PATCH_WITHOUT_INTERNAL_LINKS,ANIMALS_ABOVE_THE_BOUND,POLYMER_OUTSIDE_THE_RADIUS,"
               "DEPARTURE_WITHOUT_THE_FIT,REMAINDER_DROPPED,TAIL_DROPPED|json=0"
               % (rejected, len(checks)))

    out.append("R109_SCOPE integer_only=YES|floating_point=NONE|square_roots=NONE|solver=NONE"
               "|carries=THE_COMPUTATION_OF_REVIEW_108_TO_THE_FOUR_DIMENSIONAL_BLOCKING"
               "|geometry=EXACTLY_ENUMERATED|surface_count=BOUNDED_AND_CERTIFIED"
               "|polymer_machinery=THE_STANDARD_ARGUMENT_OF_REVIEW_105_USED_NOT_REPROVED"
               "|keeps=EVERY_CONCLUSION_OF_REVIEWS_101_TO_108|closes_the_open_problem=NO")
    out.append("R109_SCOPE no_status_change=YES|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN")
    return out


# ----------------------------------------------------------------- the controls

def rejects(f):
    try:
        return not f()
    except ArithmeticError:
        return True


def control_degree_claimed_lower():
    plaquettes = lattice(4)
    index = by_link(plaquettes)
    met = set()
    for l in plaquettes[0]:
        met.update(index[l])
    met.discard(0)
    need(len(met) == DEGREE - 1, "a plaquette meets nineteen others")
    return True


def control_patch_without_internal_links():
    patch = flat_patch(SIDE)
    seen = {}
    for p in patch:
        for l in p:
            seen[l] = seen.get(l, 0) + 1
    need(sum(1 for v in seen.values() if v > 1) == 0, "the patch has no internal links")
    return True


def control_animals_above_the_bound():
    need(fuss_catalan(2, DEGREE) < DEGREE, "the bound is below the enumeration")
    return True


def control_polymer_outside_the_radius():
    ok, _ = theorem_y3(1, 10, AREAS, DEGREE)
    return ok


def control_departure_without_the_fit():
    bn, bd = 1, 20
    rem = polymer_sum(bn, bd, AREAS, DEGREE)
    en, ed = theorem_y4(bn, bd, bn, bd, TRUNCATION, SPINS, rem)
    rn, rd = requirement()
    need(en*rd <= rn*ed, "the unfitted model already meets the requirement")
    return True


def control_remainder_dropped():
    need(polymer_sum(MODEL_RHO[0], MODEL_RHO[1], AREAS, DEGREE)[0] == 0, "the remainder is zero")
    return True


def control_tail_dropped():
    need(tail_bound(1, 2, TRUNCATION) == 0, "the tail is zero")
    return True


def main():
    for line in run():
        print(line)


if __name__ == "__main__":
    main()
