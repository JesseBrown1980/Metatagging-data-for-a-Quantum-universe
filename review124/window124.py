#!/usr/bin/env python3
"""Review 124: the per-excitation route's coupling window, and why it cannot reach the project's range.

Review 123 showed that the per-excitation route of Reviews 105 to 107 is exhausted at box-number scale
five at the beta those reviews use, and that the coupling it needs grows as s^(3/2).  It then suggested
that the blocking chain might supply the weakening.  THAT SUGGESTION WAS WRONG, AND IT IS WITHDRAWN HERE.
The route's coupling window does not merely fail to grow with the slice -- it NARROWS -- and it never
reaches the couplings at which the project's own results live.

  H1  THE BUDGET TARGET DOES NOT DEPEND ON THE COUPLING.  Review 105's x is the largest value with
      (1+x)^2 <= 1 + 1/25, which is 19803/10^6 and depends on the threshold alone: not on beta, not on the
      volume, not on the separation, not on the model.  That is what makes it legitimate to hold x fixed
      while varying beta, as Review 123 did.  Certified here from the threshold.

  H2  THE WINDOW NARROWS AS THE SLICE GROWS.  For each slice, the widest character-expansion parameter b
      the budget admits is found by bisection, with beta = c_1/c_0 recomputed from the expansion at every
      step rather than approximated by b.  At side 2 the widest Wilson coupling is 572/10^4; at side 10 it
      is 51/10^4.  The window is WIDEST AT THE SMALLEST SLICE and shrinks from there.

  H3  THE PROJECT'S OWN COUPLINGS LIE OUTSIDE THE WINDOW AT EVERY SLICE SIZE.  The checked homogeneous
      endpoint is Wilson beta 17/50 and the proof candidates reach 33/50.  Neither is admissible on ANY
      slice, including the smallest one: at side 2 they are 5.9 and 11.5 times beyond the window, and at
      the 192-plaquette slice of Review 107 they are 16.8 and 32.7 times beyond it.

  H4  SO THE TWO SIDES MOVE APART, AND NO PHYSICS INPUT IS NEEDED TO SEE IT.  Review 123 certified that
      the coupling the route REQUIRES grows as s^(3/2); this review certifies that the coupling it ADMITS
      shrinks as the slice grows.  Both come from the same budget.  The gap between what is needed and
      what is available therefore widens in both directions at once.

  H5  AND THE CONTINUUM DIRECTION MAKES IT WORSE, THOUGH THAT PART IS NOT CERTIFIED HERE.  In the
      box-number setting s is a LATTICE SIZE at a box of fixed physical size, so large s means small
      lattice spacing; by asymptotic freedom small spacing means LARGE Wilson beta, which is further from
      the window, not closer.  Asymptotic freedom is a STATED PHYSICAL INPUT, not certified in this
      repository, and H4 does not rest on it.

WHAT IS NOT CLAIMED.  Reviews 105, 106 and 107 are NOT shown to be wrong: their theorems stand, and this
review changes none of them.  What is established is the RANGE IN WHICH THEY ARE AVAILABLE.  The
box-number route is untouched, and its registered results already cover the whole window, so nothing
certified is lost.  This says nothing about whether the mass gap is within reach; it says that one of the
two routes cannot be used to extend the other.

Integers only: no floating point, no division except exact floor division, no fractions module, no solver.
Rationals are carried as integer pairs and compared by cross-multiplication."""

SEED = 20270102
GRID = 1000000
THRESHOLD = (1, 25)
BUDGET_X = 19803
SEPARATION = 2
LEVELS = 4
CONSTANT = 1
TRUNCATION = 60
TRUNCATIONS = (12, 20, 40, 60)
INSENSITIVITY_SIDE = 4
SIDES = (2, 3, 4, 6, 8, 10)
REVIEW_107_SIDE = 4
REVIEW_107_SLICE = 192
CHECKED_ENDPOINT = (17, 50)
CANDIDATE_TOP = (33, 50)
REVIEW_107_WILSON = (2, 439)
B_CEILING = 900000
REPORT = 10000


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


def binomial(n, k):
    if k < 0 or k > n:
        return 0
    out = 1
    for i in range(k):
        out = out*(n-i)//(i+1)
    return out


def ballot(k, n):
    if k < n or (k-n) % 2:
        return 0
    return binomial(k, (k-n)//2) - binomial(k, (k-n)//2 - 1)


def coefficient(bn, bd, n, cut):
    """the numerator of c_n over the common denominator bd^cut cut!, as Review 107 writes it."""
    total = 0
    for k in range(n, cut+1):
        if (k-n) % 2:
            continue
        total += raised(bn, k)*raised(bd, cut-k)*(factorial(cut)//factorial(k))*ballot(k, n)
    return total


def rle(a, b):
    need(a[1] > 0 and b[1] > 0, "a denominator is not positive")
    return a[0]*b[1] <= b[0]*a[1]


def rlt(a, b):
    need(a[1] > 0 and b[1] > 0, "a denominator is not positive")
    return a[0]*b[1] < b[0]*a[1]


def scaled(a, s):
    need(a[1] > 0, "a denominator is not positive")
    return a[0]*s//a[1]


def band_parameter(bn, bd, cut=None):
    """beta = c_1/c_0 at character-expansion parameter b = bn/bd, as an exact integer pair.

    Recomputed from the expansion; never approximated by b itself."""
    if cut is None:
        cut = TRUNCATION
    c1 = coefficient(bn, bd, 1, cut)
    c0 = coefficient(bn, bd, 0, cut)
    need(c0 > 0 and c1 > 0, "a character coefficient is not positive")
    return c1, c0


# ------------------------------------------------- H1: the target depends on the threshold alone

def h1_target(out):
    tn, td = THRESHOLD
    need(raised(GRID + BUDGET_X, 2)*td <= raised(GRID, 2)*(td + tn),
         "the budget target does not satisfy its own defining inequality")
    need(raised(GRID + BUDGET_X + 1, 2)*td > raised(GRID, 2)*(td + tn),
         "a larger target also satisfies the defining inequality")
    out.append("H1|target_x=%d/10^6|defined_by=(1+x)^2<=1+%d/%d|depends_on=THE_THRESHOLD_ALONE"
               "|not_on_beta=YES|not_on_the_volume=YES|not_on_the_separation=YES|not_on_the_model=YES"
               % (BUDGET_X, tn, td))
    out.append("H1|so_holding_x_fixed_while_varying_beta_is_LEGITIMATE=YES"
               "|this_validates_review_123_G3=YES")


# ------------------------------------------------- H2: the window, and how it narrows

def budget_holds(n, alpha_n, alpha_d, beta):
    """C sum_m (n^m/m!)(alpha beta)^{Tm} <= x, exactly."""
    w = raised(alpha_n*beta[0], SEPARATION)
    z = raised(alpha_d*beta[1], SEPARATION)
    top = factorial(LEVELS)
    total = 0
    for m in range(1, LEVELS+1):
        total += CONSTANT*raised(n, m)*raised(w, m)*(top//factorial(m))*raised(z, LEVELS-m)
    return rle((total, top*raised(z, LEVELS)), (BUDGET_X, GRID))


def widest_b(n, cut=None):
    """the widest b = j/GRID whose beta = c_1/c_0 keeps the budget at volume n."""
    lo, hi = 1, B_CEILING
    need(budget_holds(n, GRID, GRID, band_parameter(lo, GRID, cut)),
         "the budget is empty even at the strongest coupling on the grid")
    need(not budget_holds(n, GRID, GRID, band_parameter(hi, GRID, cut)),
         "the budget survives the weakest coupling on the grid")
    while lo < hi:
        mid = (lo + hi + 1)//2
        if budget_holds(n, GRID, GRID, band_parameter(mid, GRID, cut)):
            lo = mid
        else:
            hi = mid - 1
    need(budget_holds(n, GRID, GRID, band_parameter(lo, GRID, cut)),
         "the bisection kept an inadmissible coupling")
    need(not budget_holds(n, GRID, GRID, band_parameter(lo+1, GRID, cut)),
         "the bisection stopped below the widest coupling")
    return lo


def h2_window(out):
    rows = []
    for side in SIDES:
        n = 3*raised(side, 3)
        b = widest_b(n)
        wilson = (2*b, GRID)
        beta = band_parameter(b, GRID)
        rows.append((side, n, b, wilson, beta))
        out.append("H2|side=%d|N=%d|widest_b_x10^6=%d|widest_wilson_beta_x10^4=%d"
                   "|beta_at_that_b_x10^6=%d" % (side, n, b, scaled(wilson, REPORT),
                                                 scaled(beta, GRID)))
    for i in range(1, len(rows)):
        need(rows[i][2] < rows[i-1][2], "the window does not narrow as the slice grows")
    widest = rows[0]
    need(widest[0] == min(SIDES), "the widest window is not at the smallest slice")
    n = 3*raised(INSENSITIVITY_SIDE, 3)
    seen = [widest_b(n, cut) for cut in TRUNCATIONS]
    need(len(set(seen)) == 1, "the window moves with the truncation order")
    need(seen[0] == [r for r in rows if r[0] == INSENSITIVITY_SIDE][0][2],
         "the truncation sweep disagrees with the window")
    out.append("H2|window_at_side_%d_is_THE_SAME_AT_EVERY_TRUNCATION=%s|widest_b_x10^6=%d"
               "|the_window_is_a_property_of_the_MODEL_not_of_the_CUT=YES"
               % (INSENSITIVITY_SIDE, ",".join(str(c) for c in TRUNCATIONS), seen[0]))
    out.append("H2|window_is_WIDEST_AT_THE_SMALLEST_SLICE=side_%d|and_NARROWS_as_the_slice_grows=YES"
               "|widest_wilson_beta_x10^4=%d|narrowest_checked_here_x10^4=%d"
               % (widest[0], scaled(widest[3], REPORT), scaled(rows[-1][3], REPORT)))
    return rows


# ------------------------------------------------- H3: the project's couplings are outside it

def h3_outside(out, rows):
    widest_wilson = rows[0][3]
    for wn, wd, label in ((CHECKED_ENDPOINT[0], CHECKED_ENDPOINT[1], "checked_homogeneous_endpoint"),
                          (CANDIDATE_TOP[0], CANDIDATE_TOP[1], "proof_candidate_top")):
        beta = band_parameter(wn, 2*wd)
        for side, n, b, wilson, _ in rows:
            need(not budget_holds(n, GRID, GRID, beta),
                 "the route admits %s at side %d" % (label, side))
        ratio_widest = (wn*widest_wilson[1], wd*widest_wilson[0])
        at107 = [r for r in rows if r[0] == REVIEW_107_SIDE][0]
        ratio_107 = (wn*at107[3][1], wd*at107[3][0])
        out.append("H3|wilson_beta=%d/%d|%s|admissible_on_ANY_slice=NO"
                   "|times_beyond_the_widest_window_x1000=%d|times_beyond_review_107_slice_x1000=%d"
                   % (wn, wd, label, scaled(ratio_widest, 1000), scaled(ratio_107, 1000)))
    own = band_parameter(REVIEW_107_WILSON[0], 2*REVIEW_107_WILSON[1])
    at107 = [r for r in rows if r[0] == REVIEW_107_SIDE][0]
    need(budget_holds(at107[1], GRID, GRID, own),
         "Review 107's own coupling is not admissible on its own slice")
    out.append("H3|review_107_own_wilson_beta=%d/%d|beta_x10^6=%d|admissible_on_its_own_slice=YES"
               "|the_window_is_REAL_but_NARROW=YES"
               % (REVIEW_107_WILSON[0], REVIEW_107_WILSON[1], scaled(own, GRID)))
    out.append("H3|the_window_lies_STRICTLY_INSIDE_the_box_number_registered_range=YES"
               "|box_number_range=wilson_beta_up_to_%d/%d|nothing_certified_is_lost=YES"
               % (CANDIDATE_TOP[0], CANDIDATE_TOP[1]))


# ------------------------------------------------- H4 and H5: the two sides move apart

def h4_apart(out, rows):
    need(rows[0][2] > rows[-1][2], "the admitted coupling does not shrink with the slice")
    out.append("H4|review_123_certified=THE_REQUIRED_COUPLING_GROWS_AS_S^(3/2)")
    out.append("H4|this_review_certifies=THE_ADMITTED_COUPLING_SHRINKS_AS_THE_SLICE_GROWS"
               "|from_x10^4=%d|to_x10^4=%d|over_sides=%d_to_%d"
               % (scaled(rows[0][3], REPORT), scaled(rows[-1][3], REPORT), rows[0][0], rows[-1][0]))
    out.append("H4|both_from_THE_SAME_BUDGET|the_gap_widens_in_BOTH_DIRECTIONS_AT_ONCE=YES"
               "|physics_input_needed_to_see_it=NONE")
    out.append("H5|in_the_box_number_setting_s_is_A_LATTICE_SIZE_AT_FIXED_PHYSICAL_BOX"
               "|large_s=SMALL_SPACING|small_spacing=LARGE_WILSON_BETA_BY_ASYMPTOTIC_FREEDOM"
               "|which_is_FURTHER_FROM_THE_WINDOW=YES")
    out.append("H5|asymptotic_freedom=A_STATED_PHYSICAL_INPUT_NOT_CERTIFIED_IN_THIS_REPOSITORY"
               "|H4_rests_on_it=NO")
    out.append("H5|review_123_suggestion_that_the_blocking_chain_might_supply_the_weakening=WITHDRAWN"
               "|reason=THE_WINDOW_NARROWS_RATHER_THAN_WIDENS_AND_THE_CONTINUUM_DIRECTION_IS_OPPOSITE")
    out.append("H5|reviews_105_106_107_shown_to_be_wrong=NO|their_theorems=STAND"
               "|what_is_established=THE_RANGE_IN_WHICH_THEY_ARE_AVAILABLE"
               "|box_number_route=UNTOUCHED|mass_gap_out_of_reach=NOT_CLAIMED")


# ------------------------------------------------- negative controls

def rejects(f):
    try:
        f()
    except ArithmeticError:
        return True
    return False


def control_target_depends_on_beta():
    """claiming a larger target also satisfies the defining inequality: it must reject."""
    tn, td = THRESHOLD
    need(raised(GRID + BUDGET_X + 1, 2)*td <= raised(GRID, 2)*(td + tn),
         "a larger target does not satisfy the defining inequality")


def control_window_widens_with_the_slice():
    """claiming the window grows with the slice: the bisection must reject it."""
    small = widest_b(3*raised(2, 3))
    large = widest_b(3*raised(10, 3))
    need(large > small, "the window narrows as the slice grows")


def control_checked_endpoint_is_admissible():
    """claiming the checked endpoint fits on the smallest slice: the budget must reject it."""
    beta = band_parameter(CHECKED_ENDPOINT[0], 2*CHECKED_ENDPOINT[1])
    need(budget_holds(3*raised(2, 3), GRID, GRID, beta),
         "the checked endpoint is not admissible on the smallest slice")


def control_candidate_top_is_admissible():
    """claiming the proof-candidate top fits anywhere: the budget must reject it."""
    beta = band_parameter(CANDIDATE_TOP[0], 2*CANDIDATE_TOP[1])
    for side in SIDES:
        need(budget_holds(3*raised(side, 3), GRID, GRID, beta),
             "the proof-candidate top is not admissible at side %d" % side)


def control_beta_equals_b():
    """claiming beta may be read off as b itself: the expansion must reject it at a coupling that matters.

    At b = 17/100 the character ratio is 169187/10^6, not 170000/10^6; approximating beta by b would
    misstate the window, so the program recomputes it from the expansion every time."""
    b = (17, 100)
    beta = band_parameter(b[0], b[1])
    need(beta[0]*b[1] == b[0]*beta[1], "the character ratio differs from b itself")


def control_review_107_coupling_inadmissible():
    """claiming Review 107's own coupling fails on its own slice: it must reject."""
    own = band_parameter(REVIEW_107_WILSON[0], 2*REVIEW_107_WILSON[1])
    need(not budget_holds(REVIEW_107_SLICE, GRID, GRID, own),
         "Review 107's own coupling is admissible on its own slice")


def control_window_empty_everywhere():
    """claiming no coupling at all is admissible: the smallest slice must reject it."""
    need(not budget_holds(3*raised(2, 3), GRID, GRID, band_parameter(1, GRID)),
         "some coupling is admissible on the smallest slice")


def control_bisection_off_by_one():
    """claiming one grid step past the widest coupling still fits: the budget must reject it."""
    n = REVIEW_107_SLICE
    b = widest_b(n)
    need(budget_holds(n, GRID, GRID, band_parameter(b+1, GRID)),
         "one step past the widest coupling does not fit")


def control_window_moves_with_the_truncation():
    """claiming the window depends on where the expansion is cut: the sweep must reject it.

    At these couplings the expansion has converged long before the cut, so every truncation in the
    sweep gives the same widest b.  This is why mutating the truncation order is recorded as
    NON-DISCRIMINATING rather than counted as a caught mutation."""
    n = 3*raised(INSENSITIVITY_SIDE, 3)
    seen = [widest_b(n, cut) for cut in TRUNCATIONS]
    need(len(set(seen)) > 1, "the window is the same at every truncation in the sweep")


CONTROLS = (
    ("TARGET_DEPENDS_ON_BETA", control_target_depends_on_beta),
    ("WINDOW_WIDENS_WITH_THE_SLICE", control_window_widens_with_the_slice),
    ("CHECKED_ENDPOINT_IS_ADMISSIBLE", control_checked_endpoint_is_admissible),
    ("CANDIDATE_TOP_IS_ADMISSIBLE", control_candidate_top_is_admissible),
    ("BETA_EQUALS_B", control_beta_equals_b),
    ("REVIEW_107_COUPLING_INADMISSIBLE", control_review_107_coupling_inadmissible),
    ("WINDOW_EMPTY_EVERYWHERE", control_window_empty_everywhere),
    ("BISECTION_OFF_BY_ONE", control_bisection_off_by_one),
    ("WINDOW_MOVES_WITH_THE_TRUNCATION", control_window_moves_with_the_truncation),
)


def main():
    out = []
    out.append("REVIEW124|seed=%d|threshold=%d/%d|target_x=%d/10^6|separation=%d|levels=%d|truncation=%d"
               % (SEED, THRESHOLD[0], THRESHOLD[1], BUDGET_X, SEPARATION, LEVELS, TRUNCATION))
    h1_target(out)
    rows = h2_window(out)
    h3_outside(out, rows)
    h4_apart(out, rows)
    rejected = 0
    for name, f in CONTROLS:
        need(rejects(f), "the control %s was not rejected" % name)
        rejected += 1
        out.append("CONTROL|%s|REJECTED" % name)
    out.append("REVIEW124|controls=%d|all_rejected=YES" % rejected)
    out.append("REVIEW124|window_narrows_with_the_slice=YES|project_couplings_inside_it=NONE"
               "|review_123_blocking_suggestion=WITHDRAWN|theorems_moved=NONE")
    for line in out:
        print(line)


if __name__ == "__main__":
    main()
