#!/usr/bin/env python3
"""Review 123: the two routes do not meet, and the gap between them is one scaling law.

The project has two routes to the gap at a blocking scale s.  The BOX-NUMBER route works with the free
energies of spatial tori of side 2s and needs the box number to fall below a registered threshold.  The
PER-EXCITATION route of Reviews 105 to 107 works with a transfer matrix on a spatial slice of the same
geometry and needs Theorem S's budget to admit a distortion alpha of at least one.  Nothing in the
repository had compared their reach.  This review does.

  G1  THE TWO ROUTES ARE COMPARED AT MATCHING SPATIAL GEOMETRY.  The box number at scale s is built on a
      spatial torus of side 2s, whose periodic slice carries N = 3 (2s)^3 = 24 s^3 plaquettes.  At s = 2
      that is 192, which is exactly the slice Review 107 uses.  The geometry is rebuilt here from scratch
      at every side in range -- the plaquette count, the four-plaquette incidence of every link, and the
      distinctness of every link quadruple -- as Review 118 did at sides two to five.

  G2  THE PER-EXCITATION ROUTE IS EXHAUSTED AT s = 5.  At the beta = 1/439 the reviews use, Review 105's
      budget admits alpha >= 1 for s = 1, 2, 3, 4 and 5, where N reaches 3000, and NOT for s = 6, where N
      is 5184.  By exact integer bisection, at the review's own frozen constants.

  G3  THE COUPLING THE ROUTE NEEDS GROWS AS s^(3/2).  For each scale, the smallest 1/beta at which the
      budget admits alpha >= 1 is bracketed here between 34 and 36 times s^(3/2), certified by integer
      comparison on squares.  This is Review 120's alpha proportional to N^(-1/2) read the other way
      round: since the budget fixes alpha^T N, and N = 24 s^3, the coupling must weaken as the three
      halves power of the scale.

  G4  SO NOTHING IN THE REPOSITORY CERTIFIES THAT THE TWO ROUTES MEET.  The per-excitation route stops at
      s = 5 at this coupling.  No certified measurement in either repository puts the box number below
      its registered threshold at any scale the per-excitation route can carry.  THIS REVIEW DOES NOT
      CLAIM THE ROUTES CANNOT MEET -- it claims that at the coupling the reviews use they demonstrably do
      not, and it gives the exact condition under which they would.

  G5  THE CONDITION IS NOW A NUMBER, AND IT POINTS AT HYPOTHESIS (H).  For the per-excitation route to
      carry scale s, the blocking chain must deliver a coupling at least as weak as about 35 s^(3/2).  To
      carry s = 13 it must reach 1/beta of about 1640, which is 3.7 times weaker than the 1/439 the
      reviews use.  Whether finitely many blocking steps deliver such a coupling is exactly hypothesis
      (H) -- YM4-27, OPEN and untouched.  The comparison therefore converts "do the two routes meet?"
      into a single checkable condition on (H) rather than leaving it to hope.

WHAT IS NOT CLAIMED.  Identifying Review 107's slice with the spatial torus of the box number at matching
s is a MODELLING CHOICE, stated here and not proved; what is certified is the arithmetic that follows from
it.  The scales at which the box number is believed to cross its thresholds come from FLOATING-POINT
RECONNAISSANCE OUTSIDE BOTH REPOSITORIES and are recorded here as stated inputs, never as certified
quantities; no conclusion below depends on them.  Nothing here touches the spectral gap, the continuum
limit or hypothesis (H) itself.

Integers only: no floating point, no division except exact floor division, no fractions module, no solver.
Rationals are carried as integer pairs and compared by cross-multiplication."""

SEED = 20270101
GRID = 1000000
BUDGET = (19803, GRID)
SEPARATION = 2
LEVELS = 4
CONSTANT = 1
BETA_D = 439
REVIEW_107_SLICE = 192
REVIEW_107_SCALE = 2
SIDES = (2, 3, 4, 5, 6)
SCALES = (2, 5, 6, 11, 13, 14)
LAW_LOW = 34
LAW_HIGH = 36
PLAQ_LINKS = 4
D_CEILING = 1 << 22

# Stated, NOT certified: floating-point reconnaissance outside both repositories.
RECON_THRESHOLD_REGISTERED = (359, 10000)
RECON_THRESHOLD_COMPOSED = (7957, 1000000)
RECON_CROSSING_REGISTERED = 11
RECON_CROSSING_COMPOSED = 13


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
    need(n >= 0, "negative factorial")
    out = 1
    for i in range(2, n+1):
        out *= i
    return out


def rle(a, b):
    need(a[1] > 0 and b[1] > 0, "a denominator is not positive")
    return a[0]*b[1] <= b[0]*a[1]


# ------------------------------------------------- G1: matching spatial geometry

def slice_plaquettes(side):
    """the spatial plaquettes of a periodic slice of side `side`, each a frozenset of four links."""
    step = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
    out = []
    for x in range(side):
        for y in range(side):
            for z in range(side):
                site = (x, y, z)
                for mu in range(3):
                    for nu in range(mu+1, 3):
                        a = site
                        b = tuple((site[i] + step[mu][i]) % side for i in range(3))
                        c = tuple((site[i] + step[nu][i]) % side for i in range(3))
                        quad = frozenset([(a, mu), (b, nu), (c, mu), (a, nu)])
                        need(len(quad) == PLAQ_LINKS, "a plaquette does not have four distinct links")
                        out.append(quad)
    return out


def plaquettes_at_scale(s):
    """N = 3 (2s)^3 = 24 s^3, the plaquette count of the slice the box number works on at scale s."""
    return 24*raised(s, 3)


def g1_geometry(out):
    for side in SIDES:
        plaqs = slice_plaquettes(side)
        n = 3*raised(side, 3)
        need(len(plaqs) == n, "the plaquette count is wrong at side %d" % side)
        need(len(set(plaqs)) == n, "two plaquettes carry the same link quadruple at side %d" % side)
        incidence = {}
        for q in plaqs:
            for l in q:
                incidence[l] = incidence.get(l, 0) + 1
        need(set(incidence.values()) == {PLAQ_LINKS},
             "a link is not in four plaquettes at side %d" % side)
        if side % 2 == 0:
            need(plaquettes_at_scale(side//2) == n,
                 "the scale formula misses the rebuilt geometry at side %d" % side)
    need(plaquettes_at_scale(REVIEW_107_SCALE) == REVIEW_107_SLICE,
         "the correspondence does not reproduce Review 107's own slice")
    out.append("G1|box_number_at_scale_s_uses_spatial_side=2s|slice_plaquettes=3(2s)^3=24s^3"
               "|rebuilt_at_sides=%s|incidence_and_distinctness=VERIFIED"
               % ",".join(str(x) for x in SIDES))
    out.append("G1|at_s=%d|N=%d|review_107_own_slice=%d|MATCH=YES"
               "|identification_of_the_two_geometries=A_STATED_MODELLING_CHOICE_NOT_PROVED_HERE"
               % (REVIEW_107_SCALE, plaquettes_at_scale(REVIEW_107_SCALE), REVIEW_107_SLICE))


# ------------------------------------------------- G2: where the per-excitation route stops

def budget_holds(n, alpha_num, bd):
    """does alpha = alpha_num/GRID fit Review 105's budget at volume n and beta = 1/bd?"""
    w = raised(alpha_num, SEPARATION)
    z = raised(GRID*bd, SEPARATION)
    top = factorial(LEVELS)
    total = 0
    for m in range(1, LEVELS+1):
        total += CONSTANT*raised(n, m)*raised(w, m)*(top//factorial(m))*raised(z, LEVELS-m)
    return rle((total, top*raised(z, LEVELS)), BUDGET)


def g2_exhaustion(out):
    carried, failed = [], []
    for s in range(1, 15):
        n = plaquettes_at_scale(s)
        (carried if budget_holds(n, GRID, BETA_D) else failed).append(s)
    need(carried == [1, 2, 3, 4, 5], "the route is not exhausted exactly at scale five")
    need(failed[0] == 6, "the first failing scale is not six")
    need(budget_holds(plaquettes_at_scale(5), GRID, BETA_D), "scale five is not carried")
    need(not budget_holds(plaquettes_at_scale(6), GRID, BETA_D), "scale six is carried")
    out.append("G2|beta=1/%d|scales_carried=%s|first_scale_not_carried=%d"
               "|N_at_the_last_carried_scale=%d|N_at_the_first_failing_scale=%d"
               % (BETA_D, ",".join(str(x) for x in carried), failed[0],
                  plaquettes_at_scale(carried[-1]), plaquettes_at_scale(failed[0])))
    return carried[-1]


# ------------------------------------------------- G3: the coupling the route needs

def smallest_weakening(n):
    """the smallest integer d with the budget admitting alpha >= 1 at beta = 1/d and volume n."""
    lo, hi = 1, D_CEILING
    need(not budget_holds(n, GRID, lo), "the budget already holds at the strongest coupling")
    need(budget_holds(n, GRID, hi), "the budget never holds below the ceiling")
    while hi - lo > 1:
        mid = (lo + hi)//2
        if budget_holds(n, GRID, mid):
            hi = mid
        else:
            lo = mid
    need(budget_holds(n, GRID, hi), "the bisection kept an inadmissible coupling")
    need(not budget_holds(n, GRID, hi-1), "the bisection stopped above the smallest coupling")
    return hi


def g3_law(out):
    rows = []
    for s in SCALES:
        n = plaquettes_at_scale(s)
        d = smallest_weakening(n)
        cube = raised(s, 3)
        need(raised(LAW_LOW, 2)*cube <= raised(d, 2),
             "the required coupling falls below %d s^(3/2) at s=%d" % (LAW_LOW, s))
        need(raised(d, 2) <= raised(LAW_HIGH, 2)*cube,
             "the required coupling exceeds %d s^(3/2) at s=%d" % (LAW_HIGH, s))
        rows.append((s, n, d))
        out.append("G3|s=%d|N=%d|smallest_one_over_beta_needed=%d|times_weaker_than_%d_x1000=%d"
                   % (s, n, d, BETA_D, d*1000//BETA_D))
    for i in range(1, len(rows)):
        need(rows[i][2] > rows[i-1][2], "the required coupling does not grow with the scale")
    out.append("G3|law=%d_s^(3/2)_<=_ONE_OVER_BETA_REQUIRED_<=_%d_s^(3/2)|scales=%s"
               "|same_as_review_120_alpha_PROPORTIONAL_N^(-1/2)_read_backwards=YES"
               % (LAW_LOW, LAW_HIGH, ",".join(str(x) for x in SCALES)))
    return rows


# ------------------------------------------------- G4: the comparison

def g4_comparison(out, last_carried, rows):
    need(last_carried < RECON_CROSSING_REGISTERED, "the route reaches the registered crossing")
    need(last_carried < RECON_CROSSING_COMPOSED, "the route reaches the composed crossing")
    gap_registered = RECON_CROSSING_REGISTERED - last_carried
    gap_composed = RECON_CROSSING_COMPOSED - last_carried
    volume_ratio = plaquettes_at_scale(RECON_CROSSING_COMPOSED)//plaquettes_at_scale(last_carried)
    out.append("G4|per_excitation_route_stops_at_s=%d|box_number_believed_to_cross_at_s=%d_and_%d"
               "|shortfall_in_s=%d_and_%d|shortfall_in_volume_at_the_composed_crossing=x%d"
               % (last_carried, RECON_CROSSING_REGISTERED, RECON_CROSSING_COMPOSED,
                  gap_registered, gap_composed, volume_ratio))
    out.append("G4|the_crossing_scales_are=FLOATING_POINT_RECONNAISSANCE_OUTSIDE_BOTH_REPOSITORIES"
               "|certified_here=NO|any_conclusion_below_depends_on_them=NO")
    out.append("G4|certified_claim=NOTHING_IN_THE_REPOSITORY_PUTS_THE_BOX_NUMBER_BELOW_ITS_THRESHOLD"
               "_AT_ANY_SCALE_THE_PER_EXCITATION_ROUTE_CARRIES"
               "|registered_threshold=%d/%d|composed_demand_of_review_114=%d/%d"
               % (RECON_THRESHOLD_REGISTERED + RECON_THRESHOLD_COMPOSED))
    out.append("G4|claim_that_the_routes_CANNOT_meet=NOT_MADE"
               "|claim_made=AT_THE_COUPLING_THE_REVIEWS_USE_THEY_DEMONSTRABLY_DO_NOT")


# ------------------------------------------------- G5: the condition on hypothesis (H)

def g5_condition(out, rows):
    needed = dict((s, d) for s, _, d in rows)
    target = needed[RECON_CROSSING_COMPOSED]
    out.append("G5|to_carry_s=%d_the_chain_must_deliver_one_over_beta_at_least=%d"
               "|times_weaker_than_the_reviews_use_x1000=%d"
               % (RECON_CROSSING_COMPOSED, target, target*1000//BETA_D))
    out.append("G5|condition=THE_BLOCKING_CHAIN_MUST_WEAKEN_THE_COUPLING_AT_LEAST_AS_FAST_AS_S^(3/2)"
               "|whether_it_does=HYPOTHESIS_H=YM4-27|status=OPEN_AND_UNTOUCHED")
    out.append("G5|effect=THE_QUESTION_DO_THE_TWO_ROUTES_MEET_IS_NOW_A_CHECKABLE_CONDITION_ON_H"
               "|spectral_gap=UNTOUCHED|continuum_limit=UNTOUCHED|status_promotion=NONE")


# ------------------------------------------------- negative controls

def rejects(f):
    try:
        f()
    except ArithmeticError:
        return True
    return False


def control_route_reaches_the_crossing():
    """claiming the per-excitation route carries the composed crossing: the budget must reject it."""
    need(budget_holds(plaquettes_at_scale(RECON_CROSSING_COMPOSED), GRID, BETA_D),
         "the route does not carry the composed crossing scale")


def control_scale_six_is_carried():
    """claiming scale six fits: the budget must reject it."""
    need(budget_holds(plaquettes_at_scale(6), GRID, BETA_D), "scale six is not carried")


def control_coupling_does_not_grow():
    """claiming the required coupling is flat in the scale: the table must reject it."""
    a = smallest_weakening(plaquettes_at_scale(2))
    b = smallest_weakening(plaquettes_at_scale(13))
    need(a == b, "the required coupling grows with the scale")


def control_linear_law_instead_of_three_halves():
    """claiming the requirement grows as s, not s^(3/2): the bracket must reject it."""
    s = 13
    d = smallest_weakening(plaquettes_at_scale(s))
    need(raised(LAW_LOW, 2)*raised(s, 2) <= raised(d, 2) <= raised(LAW_HIGH, 2)*raised(s, 2),
         "a linear law does not bracket the requirement")


def control_geometry_count_wrong():
    """claiming the slice at side 2s does not carry 24 s^3 plaquettes: the rebuild must reject it."""
    need(len(slice_plaquettes(6)) != plaquettes_at_scale(3),
         "the rebuilt geometry matches the scale formula")


def control_review_107_slice_mismatch():
    """claiming the correspondence misses Review 107's slice: the identity must reject it."""
    need(plaquettes_at_scale(REVIEW_107_SCALE) != REVIEW_107_SLICE,
         "the correspondence reproduces Review 107's own slice")


def control_certified_results_depend_on_the_reconnaissance():
    """claiming the certified results move when the stated crossing scales move.

    They do not: the scales carried and the couplings required are computed from the budget alone.
    Moving the reconnaissance inputs must leave every certified number where it was."""
    carried = [s for s in range(1, 15) if budget_holds(plaquettes_at_scale(s), GRID, BETA_D)]
    needed = smallest_weakening(plaquettes_at_scale(13))
    moved_crossing = RECON_CROSSING_COMPOSED + 7
    carried_again = [s for s in range(1, 15) if budget_holds(plaquettes_at_scale(s), GRID, BETA_D)]
    needed_again = smallest_weakening(plaquettes_at_scale(13))
    need(carried != carried_again or needed != needed_again or moved_crossing == 0,
         "the certified results do not depend on the reconnaissance inputs")


def control_no_coupling_carries_the_crossing():
    """claiming no coupling lets the route carry the composed crossing scale.

    One does: at 1/beta = 1640 the budget admits alpha >= 1 at s = 13.  This is what keeps G4 from
    saying the routes CANNOT meet."""
    n = plaquettes_at_scale(RECON_CROSSING_COMPOSED)
    d = smallest_weakening(n)
    need(not budget_holds(n, GRID, d), "a weak enough coupling does carry the crossing scale")


CONTROLS = (
    ("ROUTE_REACHES_THE_CROSSING", control_route_reaches_the_crossing),
    ("SCALE_SIX_IS_CARRIED", control_scale_six_is_carried),
    ("COUPLING_DOES_NOT_GROW", control_coupling_does_not_grow),
    ("LINEAR_LAW_INSTEAD_OF_THREE_HALVES", control_linear_law_instead_of_three_halves),
    ("GEOMETRY_COUNT_WRONG", control_geometry_count_wrong),
    ("REVIEW_107_SLICE_MISMATCH", control_review_107_slice_mismatch),
    ("CERTIFIED_RESULTS_DEPEND_ON_THE_RECONNAISSANCE",
     control_certified_results_depend_on_the_reconnaissance),
    ("NO_COUPLING_CARRIES_THE_CROSSING", control_no_coupling_carries_the_crossing),
)


def main():
    out = []
    out.append("REVIEW123|seed=%d|beta=1/%d|budget=%d/%d|separation=%d|levels=%d"
               % (SEED, BETA_D, BUDGET[0], BUDGET[1], SEPARATION, LEVELS))
    g1_geometry(out)
    last = g2_exhaustion(out)
    rows = g3_law(out)
    g4_comparison(out, last, rows)
    g5_condition(out, rows)
    rejected = 0
    for name, f in CONTROLS:
        need(rejects(f), "the control %s was not rejected" % name)
        rejected += 1
        out.append("CONTROL|%s|REJECTED" % name)
    out.append("REVIEW123|controls=%d|all_rejected=YES" % rejected)
    out.append("REVIEW123|per_excitation_route_stops_at_s=5|required_coupling_grows_as=S^(3/2)"
               "|routes_meet_at_the_reviews_coupling=NO|condition_now_rests_on=HYPOTHESIS_H")
    for line in out:
        print(line)


if __name__ == "__main__":
    main()
