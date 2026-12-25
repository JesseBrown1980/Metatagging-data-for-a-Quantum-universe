#!/usr/bin/env python3
"""Review 112: the coupling convention of Corollary B4, and Lemma B1 repaired.

A CORRECTION.  It takes nothing back from Lemma B2 or Theorem B3 of YM4-SHARP-R111, from
YM4-CLOSE-R110 or from anything earlier, and it closes nothing.

C1.  The project's weight is exp(beta * HALF the trace), fixed in section 1 of Review 93 and used by
Reviews 85, 88, 90, 91 and 93.  The character expansion of Review 111 expands exp(b * chi_1) with
chi_1 = Tr U, so its parameter is b = beta/2.  Corollary B4 fed the Wilson coupling 23/10 into it
directly, and so evaluated the theory at beta = 23/5 rather than at 23/10.

C2.  Read correctly, the suppression at the physical point is 958558/10^6, which is BELOW ONE.  Review
111 reported 1394932/10^6 and said there is no suppression at all; both are WITHDRAWN.  The window
between the criterion and the physical point is a factor of 62, not 124.  Review 111's own assertion
that the suppression exceeds one FAILS at the corrected coupling, which a control here certifies.

C3.  Lemma B1 of Review 111 said the shared-link route gives nothing at all.  That is too strong.  The
least number of shared links really is one at every area enumerated, which is what refutes the A-1 the
argument wanted, and six plaquettes really can meet along a single link.  But one shared link joins at
most six plaquettes, so a connected animal of area A has at least ceil((A-1)/5) shared links, and from
area seven upward that exceeds one: a per-plaquette factor does survive.  THE RADIUS IS NOT RECOMPUTED
HERE.  It would have to pass through the polymer remainder, which Review 111 uses as a relative error
without deriving it; that derivation is recorded here as OPEN rather than assumed.

This correction was found by an adversarial agent review, not by the author of Review 111.

Nothing in Reviews 101 to 110 changes.  No status is promoted.  YM4-LANDING-R94 stays CONDITIONAL, the
checked homogeneous endpoint stays at beta <= 17/50, and the continuum mass gap stays OPEN.

Integer arithmetic only.  No floating point, no solver, no library beyond the standard one.
"""

SPINS = 16
TRUNCATION = 40
REPORT = 1000000
CRITERION = (18494, 1000000)          # Lemma B2 of Review 111, unchanged
WILSON = (23, 10)                     # the physical point, in the project's own convention
HALF = 2                              # the weight is exp(beta * Tr U / HALF)
DIM = 4
SIDE = 6
AREAS = 5
EXACT = (0, 1, 20, 458, 11132, 280175)
LINK_PLAQUETTES = 6                   # every link lies in exactly 6 plaquettes in four dimensions
JOIN = LINK_PLAQUETTES - 1            # one shared link joins at most 6, so each adds at most 5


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

def least_shared_links(side, areas):
    """the enumerated animal counts and the least shared-link count, by Review 111's own routine."""
    plaquettes = lattice(side)
    index = by_link(plaquettes)
    need(set(len(v) for v in index.values()) == {LINK_PLAQUETTES},
         "a link is not in exactly six plaquettes")
    counts, least = animals(plaquettes, index, 0, areas)
    for a in range(1, areas+1):
        need(counts[a] == EXACT[a], "an animal count moved")
    return counts, least


def six_on_one_link(side):
    """the six plaquettes carrying one fixed link: area six, and exactly one shared link."""
    plaquettes = lattice(side)
    index = by_link(plaquettes)
    link = next(l for l, ps in index.items() if len(ps) == LINK_PLAQUETTES)
    shape = frozenset(index[link])
    need(len(shape) == LINK_PLAQUETTES, "the six plaquettes of a link were not found")
    return shape, shared_links(plaquettes, shape)


def join_bound(a):
    """ceil((a-1)/JOIN): a connected animal of area a has at least this many shared links."""
    need(a >= 1, "area below one")
    return -(-(a-1)//JOIN)


def suppression(num, den):
    """the level-one character ratio at coupling num/den, as an exact interval (low, high)."""
    return ratios(num, den, TRUNCATION, SPINS)[1][0]


def shown_lower(pair):
    v = pair[0]*REPORT//pair[1]
    need(v*pair[1] <= pair[0]*REPORT, "the reported value is not a lower bound")
    return v


def run():
    out = []

    wrong = suppression(WILSON[0], WILSON[1])                  # what Review 111 computed
    right = suppression(WILSON[0], WILSON[1]*HALF)             # what the convention asks for
    need(wrong[0] > wrong[1], "the uncorrected reading is not above one")
    need(right[0] < right[1], "the corrected reading is not below one")
    out.append("R112_C1 statement=THE_PHYSICAL_COUPLING_WAS_NOT_HALVED"
               "|evidence=RECOMPUTED_IN_BOTH_CONVENTIONS"
               "|project_weight=exp(beta*TrU/2)_REVIEW_93_SECTION_1"
               "|expansion_parameter_is=beta/2|review_111_passed=beta"
               "|so_it_evaluated=%d/%d|intended=%d/%d|json=0"
               % (WILSON[0]*HALF, WILSON[1], WILSON[0], WILSON[1]))

    lo_wrong, lo_right = shown_lower(wrong), shown_lower(right)
    ratio_wrong = WILSON[0]*CRITERION[1]//(WILSON[1]*CRITERION[0])
    ratio_right = WILSON[0]*CRITERION[1]//(WILSON[1]*HALF*CRITERION[0])
    need(lo_right < REPORT, "the corrected suppression is not below one on the grid")
    need(lo_wrong > REPORT, "the reported suppression was not above one on the grid")
    # moving the truncation cannot pass unnoticed
    need(2*ratio_right <= ratio_wrong + 1, "the corrected window is not about half the reported one")
    # frozen structural pins: both readings and both windows, so that loosening a comparison or
    need((lo_wrong, lo_right) == (1394932, 958558), "a reported suppression moved")
    need((ratio_wrong, ratio_right) == (124, 62), "a window ratio moved")
    out.append("R112_C2 statement=THE_SUPPRESSION_AT_THE_PHYSICAL_POINT_IS_BELOW_ONE"
               "|withdrawn=REVIEW_111_COROLLARY_B4_SUPPRESSION_AND_WINDOW"
               "|reported_was=%d/%d|corrected_is=%d/%d|above_one=NO"
               "|no_suppression_at_all=WITHDRAWN|criterion=%d/%d|physical=%d/%d"
               "|window_reported_was=%d|window_is=%d|json=0"
               % (lo_wrong, REPORT, lo_right, REPORT,
                  CRITERION[0], CRITERION[1], WILSON[0], WILSON[1], ratio_wrong, ratio_right))

    counts, least = least_shared_links(SIDE, AREAS)
    enumerated = tuple(least[a] for a in range(1, AREAS+1))
    need(enumerated == (0, 1, 1, 1, 1), "the enumerated minima moved")
    need(all(join_bound(a) <= least[a] for a in range(1, AREAS+1)),
         "the join bound exceeds an enumerated minimum")
    need(all(least[a] < a-1 for a in range(3, AREAS+1)), "the A-1 claim is not refuted")
    shape, shared = six_on_one_link(SIDE)
    need(shared == 1, "six plaquettes on one link do not share exactly one link")
    first = next(a for a in range(1, 400) if join_bound(a) >= 2)
    need(first == JOIN + 2, "the first area with two forced shared links moved")
    out.append("R112_C3 statement=LEMMA_B1_IS_WEAKENED_NOT_CLOSED"
               "|least_shared_links_by_area=%s|wanted_A_minus_one=%s|A_minus_one_refuted=YES"
               "|a_link_lies_in=%d_plaquettes|six_plaquettes_on_one_link_share=%d_link"
               "|one_shared_link_joins_at_most=%d|forced_shared_links=ceil((A-1)/%d)"
               "|first_area_with_two=%d|a_per_plaquette_factor_survives_from_there=YES"
               "|radius_recomputed_here=NO"
               "|reason=THE_POLYMER_REMAINDER_OF_REVIEW_111_IS_USED_WITHOUT_DERIVATION|json=0"
               % (",".join(str(v) for v in enumerated),
                  ",".join(str(a-1) for a in range(1, AREAS+1)),
                  LINK_PLAQUETTES, shared, LINK_PLAQUETTES, JOIN, first))

    out.append("R112_OPEN statement=WHAT_THIS_CORRECTION_LEAVES_OPEN"
               "|the_polymer_remainder_as_a_relative_error=NOT_DERIVED"
               "|the_radius_gain_from_the_forced_shared_links=NOT_COMPUTED"
               "|the_window=STILL_OPEN_AT_A_FACTOR_OF_%d|json=0" % ratio_right)
    return out


def control_convention_not_halved():
    r = suppression(WILSON[0], WILSON[1])
    need(r[0] < r[1], "the uncorrected coupling is below one")


def control_corrected_claimed_above_one():
    r = suppression(WILSON[0], WILSON[1]*HALF)
    need(r[0] > r[1], "the corrected coupling is above one")


def control_window_still_124():
    need(WILSON[0]*CRITERION[1]//(WILSON[1]*HALF*CRITERION[0]) == 124, "the window is still 124")


def control_join_number_claimed_four():
    _, shared = six_on_one_link(SIDE)
    need(shared >= -(-(LINK_PLAQUETTES-1)//(JOIN-1)), "four cannot be the join number")


def control_join_bound_off_by_one():
    need(-(-(1-1)//JOIN) >= 1, "the bound is not one at area one")


def control_link_incidence_changed():
    plaquettes = lattice(SIDE)
    index = by_link(plaquettes)
    need(set(len(v) for v in index.values()) == {2*DIM-1}, "the link incidence is 2*dim-1")


def control_broken_power_helper():
    def bad(x, n):
        out, base, e = 1, x, n
        while e:
            if e & 2:
                out *= base
            e >>= 1
            if e:
                base *= base
        return out
    need(bad(3, 5) == raised(3, 5), "the broken power helper agrees")


def control_tail_not_summable():
    character_tail(WILSON[0], 1, TRUNCATION)


def main():
    for line in run():
        print(line)
    checks = (control_convention_not_halved, control_corrected_claimed_above_one,
              control_window_still_124, control_join_number_claimed_four,
              control_join_bound_off_by_one, control_link_incidence_changed,
              control_broken_power_helper, control_tail_not_summable)
    bad = 0
    for c in checks:
        try:
            c()
        except ArithmeticError:
            bad += 1
    need(bad == len(checks), "controls")
    print("R112_CONTROLS|uncorrected_claimed_below_one=REJECTED|corrected_claimed_above_one=REJECTED"
          "|window_claimed_124=REJECTED|join_number_claimed_four=REJECTED"
          "|join_bound_off_by_one=REJECTED|link_incidence_changed=REJECTED"
          "|broken_power_helper=REJECTED|tail_not_summable=REJECTED|rejected=%d/%d|json=0"
          % (bad, len(checks)))
    print("R112_SCOPE|class=CORRECTION|node=YM4-CORRECT-R112"
          "|corrects=YM4-SHARP-R111_COROLLARY_B4_AND_LEMMA_B1"
          "|withdrawn=THE_SUPPRESSION_EXCEEDS_ONE,THE_WINDOW_IS_124,THE_SHARED_LINK_ROUTE_GIVES_NOTHING"
          "|stands=LEMMA_B2_AND_THEOREM_B3_OF_YM4-SHARP-R111"
          "|conclusions_of_YM4-BOUND-R101_TO_YM4-CLOSE-R110=UNCHANGED"
          "|radius=UNCHANGED|advances_the_open_question=NO|closes_the_open_problem=NO"
          "|found_by=AN_ADVERSARIAL_AGENT_REVIEW_NOT_BY_THE_AUTHOR"
          "|second_reviewer=NONE|human_review=NONE|external_review=NONE|status_promotion=NONE"
          "|R94_stays=CONDITIONAL|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN|json=0")


if __name__ == "__main__":
    main()
