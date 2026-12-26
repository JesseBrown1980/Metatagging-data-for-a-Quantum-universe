#!/usr/bin/env python3
"""Review 120: the volume Review 105 said it had removed is still there, as the square root.

The headline of Review 105, repeated in P3 and P4 of its targets file, is that after Theorem S "the
requirement no longer carries N at all".  The requirement it means is the budget

    C sum_{m=1}^{L} (N^m / m!) (alpha beta)^{T m}  <=  x,

with the review's own frozen constants C = 1, L = 4, T = 2, beta = 1/439 and x = 19803/10^6.  N appears in
it explicitly.  What the headline can only mean is that the largest admissible alpha does not depend on N.
It does.

  D1  alpha_max^2 TIMES N IS CONSTANT.  Found by exact integer bisection on the same 10^-6 grid the
      review uses, at the review's own constants: as N runs 48, 192, 768, 3072 the largest admissible
      alpha runs 8.873130, 4.436565, 2.218282, 1.109141 -- halving each time N quadruples -- and the
      product alpha_max^2 N stays at 3779.15 throughout.  The 4.436565 in the middle row is the value in
      Review 105's own frozen receipt, at its own N = 192.  The budget is governed by its m = 1 term,
      which is N (alpha beta)^T, so what the budget fixes is alpha^T N, and at the frozen T = 2 that is
      alpha^2 N.

  D2  THE BUDGET IS EMPTY AT N = 3780.  Beyond that there is no alpha >= 1 at all, and alpha >= 1 is what
      the hypothesis means: alpha < 1 would say the perturbed ratios are smaller than the unperturbed
      ones at every level.  The slice of Review 107 carries N = 192 plaquettes, so the review's own case
      sits a factor of about twenty inside the wall; a slice of side 11 or more does not.

  D3  THE HONEST STATEMENT IS alpha PROPORTIONAL TO N^{-1/2}.  That is the same exponent Review 118
      reaches from the other side: the vacuum-to-level-4 block of a sum of N one-plaquette departures has
      one entry per plaquette with orthogonal images, so its norm is sqrt(N) eps beta^2 and the constant
      of (A2) carries the volume as sqrt(N).  Two independent routes, the same power of the volume.  The
      gain of Reviews 105 to 107 over the triangle inequality is real -- sqrt(N) in place of N -- and it
      is not the removal of N.

  D4  THE CLAIM IS WITHDRAWN.  "The requirement no longer carries N at all" is replaced by "the
      requirement carries N as alpha^T N, so the per-excitation allowance falls as N^{-1/T}, and at the
      frozen T = 2 as the inverse square root of the volume".

WHAT IS NOT CLAIMED.  This review does not touch Theorems R and S of Review 105 themselves, whose written
proofs the audit found valid, nor the arithmetic of the budget.  What is withdrawn is a statement about
that budget, not the budget.

Integers only: no floating point, no division except exact floor division, no fractions module, no solver.
The bisection compares exact rationals by cross-multiplication.  Decimals are printed by exact long
division, truncated toward zero."""

SEED = 20261229
GRID = 1000000
BETA = (1, 439)
SEPARATION = 2
LEVELS = 4
CONSTANT = 1
BUDGET = (19803, GRID)
RECEIPT_ALPHA = 4436565
RECEIPT_SLICE = 192
VOLUMES = (48, 192, 768, 3072)
ALPHA_CEILING = 1000000000
REPORT = 1000000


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


def rlt(a, b):
    need(a[1] > 0 and b[1] > 0, "a denominator is not positive")
    return a[0]*b[1] < b[0]*a[1]


def decimal(n, d, places):
    """the exact decimal expansion of n/d, truncated toward zero.  Long division, no floats."""
    need(d != 0, "a zero denominator")
    sign = "-" if (n < 0) != (d < 0) else ""
    n, d = abs(n), abs(d)
    whole, rem = divmod(n, d)
    s = "%s%d." % (sign, whole)
    for _ in range(places):
        rem *= 10
        digit, rem = divmod(rem, d)
        s += str(digit)
    return s


# ------------------------------------------------- the budget of Theorem S

def level_sum(c, n, an, ad, bn, bd, t, mlo, mhi):
    """C sum_{m=mlo}^{mhi} (n^m/m!) (alpha beta)^{t m}, as an exact integer pair.

    alpha = an/ad, beta = bn/bd.  Review 105's own budget, written with a common denominator."""
    need(mhi >= mlo >= 0, "the level range is empty")
    w = raised(an*bn, t)
    z = raised(ad*bd, t)
    top = factorial(mhi)
    total = 0
    for m in range(mlo, mhi+1):
        total += c*raised(n, m)*raised(w, m)*(top//factorial(m))*raised(z, mhi-m)
    return total, top*raised(z, mhi)


def budget_holds(n, alpha_num):
    """does alpha = alpha_num/GRID fit the budget at volume n?"""
    lhs = level_sum(CONSTANT, n, alpha_num, GRID, BETA[0], BETA[1], SEPARATION, 1, LEVELS)
    return rle(lhs, BUDGET)


def largest_alpha(n):
    """the largest alpha on the 10^-6 grid that fits the budget at volume n, by exact bisection."""
    if not budget_holds(n, 1):
        return 0
    lo, hi = 1, ALPHA_CEILING
    need(not budget_holds(n, hi), "the ceiling is inside the budget")
    while hi - lo > 1:
        mid = (lo + hi)//2
        if budget_holds(n, mid):
            lo = mid
        else:
            hi = mid
    need(budget_holds(n, lo), "the bisection kept an inadmissible alpha")
    need(not budget_holds(n, lo+1), "the bisection stopped below the largest alpha")
    return lo


# ------------------------------------------------- D1: alpha^2 N is constant

def d1_constant_product(out):
    products = []
    previous = None
    for n in VOLUMES:
        a = largest_alpha(n)
        need(a > 0, "the budget is empty at N = %d" % n)
        product = (a*a*n, GRID*GRID)
        products.append((n, a, product))
        if previous is not None:
            need(2*a <= previous + 2 and 2*a >= previous - 2,
                 "alpha does not halve when N quadruples at N = %d" % n)
        previous = a
        out.append("D1|N=%d|alpha_max=%s|alpha_max^2_times_N=%s"
                   % (n, decimal(a, GRID, 6), decimal(product[0], product[1], 2)))
    lo = min(p for _, _, p in products)
    hi = max(p for _, _, p in products)
    spread = (hi[0]*lo[1] - lo[0]*hi[1], hi[1]*lo[1])
    coarse_n, coarse_a, _ = products[0]
    two_steps = (coarse_n*(raised(coarse_a+2, 2) - raised(coarse_a, 2)), GRID*GRID)
    need(rle(spread, two_steps),
         "the product alpha^2 N moves by more than two steps of the alpha grid")
    need(rlt(spread, (1, 100)), "the product alpha^2 N is not constant across the volumes")
    receipt = largest_alpha(RECEIPT_SLICE)
    need(receipt == RECEIPT_ALPHA, "the bisection does not reproduce Review 105's own receipt value")
    out.append("D1|review_105_receipt_alpha_at_N=%d|reproduced=%s|spread_of_the_product_x10^6=%d"
               "|two_steps_of_the_alpha_grid_x10^6=%d"
               % (RECEIPT_SLICE, decimal(receipt, GRID, 6), spread[0]*REPORT//spread[1],
                  two_steps[0]*REPORT//two_steps[1]))
    out.append("D1|the_budget_fixes=ALPHA_TO_THE_T_TIMES_N|at_the_frozen_T=%d|that_is=ALPHA_SQUARED_TIMES_N"
               % SEPARATION)
    return products


def d1_the_leading_term(out):
    """the m = 1 term alone already nearly exhausts the budget, which is why alpha^T N is what is fixed."""
    a = RECEIPT_ALPHA
    one = level_sum(CONSTANT, RECEIPT_SLICE, a, GRID, BETA[0], BETA[1], SEPARATION, 1, 1)
    whole = level_sum(CONSTANT, RECEIPT_SLICE, a, GRID, BETA[0], BETA[1], SEPARATION, 1, LEVELS)
    need(rle(one, whole), "the first term exceeds the whole sum")
    need(rle(whole, BUDGET), "the receipt's own alpha does not fit the budget")
    share = (one[0]*whole[1]*REPORT, one[1]*whole[0])
    out.append("D1|m=1_term_share_of_the_level_sum_x10^6=%d|levels_summed=%d"
               % (share[0]//share[1], LEVELS))


# ------------------------------------------------- D2: where the budget empties

def d2_wall(out):
    lo, hi = RECEIPT_SLICE, 1 << 20
    need(budget_holds(lo, GRID), "the budget is already empty at the review's own slice")
    need(not budget_holds(hi, GRID), "the search ceiling still fits the budget")
    while hi - lo > 1:
        mid = (lo + hi)//2
        if budget_holds(mid, GRID):
            lo = mid
        else:
            hi = mid
    need(budget_holds(lo, GRID), "the bisection kept an empty volume")
    need(not budget_holds(lo+1, GRID), "the bisection stopped below the wall")
    need(lo + 1 == 3780, "the budget empties at a volume other than 3780")
    out.append("D2|largest_volume_with_alpha_at_least_one=%d|budget_empty_from=%d"
               "|review_107_slice=%d|margin_in_volume=%d"
               % (lo, lo+1, RECEIPT_SLICE, lo//RECEIPT_SLICE))
    side = 2
    while 3*side*side*side <= lo:
        side += 1
    out.append("D2|smallest_slice_side_with_an_empty_budget=%d|its_N=%d" % (side, 3*side*side*side))
    return lo + 1


# ------------------------------------------------- D3: the law, and the agreement with Review 118

def d3_law(out, products):
    for n, a, _ in products:
        squared = (a*a*n, GRID*GRID)
        need(rlt((3779, 1), squared) and rlt(squared, (3780, 1)),
             "the product leaves the measured band at N = %d" % n)
    first = products[0]
    last = products[-1]
    ratio_volume = last[0]//first[0]
    need(ratio_volume == 64, "the volumes do not span a factor sixty-four")
    need(first[1]//last[1] == 8, "alpha does not fall by the square root of the volume ratio")
    out.append("D3|volume_ratio=%d|alpha_ratio=%d|square_root_of_the_volume_ratio=%d"
               "|law=ALPHA_PROPORTIONAL_TO_N_TO_THE_MINUS_ONE_HALF"
               % (ratio_volume, first[1]//last[1], 8))
    out.append("D3|review_118_B4_reaches_the_same_exponent_from_the_norm_of_the_block=SQRT_N"
               "|two_independent_routes=AGREE")
    out.append("D3|gain_over_the_triangle_inequality=SQRT_N_IN_PLACE_OF_N|removal_of_N=NO")


def d4_withdrawal(out):
    out.append("D4|review_105_claim_the_requirement_no_longer_carries_N_at_all=WITHDRAWN")
    out.append("D4|replacement=THE_REQUIREMENT_CARRIES_N_AS_ALPHA_TO_THE_T_TIMES_N"
               "|per_excitation_allowance_falls_as=N_TO_THE_MINUS_ONE_OVER_T"
               "|at_the_frozen_T=%d|that_is=INVERSE_SQUARE_ROOT_OF_THE_VOLUME" % SEPARATION)
    out.append("D4|theorems_R_and_S_of_review_105=UNTOUCHED|the_budget_arithmetic=UNTOUCHED")


# ------------------------------------------------- negative controls

def rejects(f):
    try:
        f()
    except ArithmeticError:
        return True
    return False


def control_alpha_independent_of_the_volume():
    """the withdrawn claim itself: alpha_max must move with N."""
    need(largest_alpha(48) == largest_alpha(3072), "alpha_max depends on the volume")


def control_product_not_constant():
    """claiming alpha^2 N drifts: the constancy test must reject it."""
    values = []
    for n in VOLUMES:
        a = largest_alpha(n)
        values.append((a*a*n, GRID*GRID))
    lo, hi = min(values), max(values)
    spread = (hi[0]*lo[1] - lo[0]*hi[1], hi[1]*lo[1])
    a0 = largest_alpha(VOLUMES[0])
    one_step = (VOLUMES[0]*(raised(a0+1, 2) - raised(a0, 2)), GRID*GRID)
    need(rle(spread, one_step), "the product moves by more than one step of the alpha grid")


def control_first_power_instead_of_the_square():
    """claiming alpha N is what is fixed: the halving test must reject it."""
    a48, a3072 = largest_alpha(48), largest_alpha(3072)
    need(a48*48 == a3072*3072, "alpha N is not the invariant")


def control_budget_survives_past_the_wall():
    """claiming an admissible alpha beyond the wall: the budget must reject it."""
    need(budget_holds(3780, GRID), "the budget is empty at 3780")


def control_wall_already_at_the_slice():
    """claiming the review's own slice is past the wall: the margin must reject it."""
    need(not budget_holds(RECEIPT_SLICE, GRID), "the review's own slice fits the budget")


def control_receipt_alpha_not_reproduced():
    """claiming a different alpha at the review's own N: the receipt must reject it."""
    need(largest_alpha(RECEIPT_SLICE) != RECEIPT_ALPHA, "the receipt value is reproduced exactly")


def control_leading_term_is_negligible():
    """claiming the m = 1 term is a small part of the sum: the share must reject it."""
    a = RECEIPT_ALPHA
    one = level_sum(CONSTANT, RECEIPT_SLICE, a, GRID, BETA[0], BETA[1], SEPARATION, 1, 1)
    whole = level_sum(CONSTANT, RECEIPT_SLICE, a, GRID, BETA[0], BETA[1], SEPARATION, 1, LEVELS)
    need(one[0]*whole[1]*2 < whole[0]*one[1], "the first term carries most of the sum")


def control_bisection_off_by_one():
    """claiming one more grid step fits: the budget must reject it."""
    a = largest_alpha(RECEIPT_SLICE)
    need(budget_holds(RECEIPT_SLICE, a+1), "one grid step above the largest alpha does not fit")


CONTROLS = (
    ("ALPHA_INDEPENDENT_OF_THE_VOLUME", control_alpha_independent_of_the_volume),
    ("PRODUCT_NOT_CONSTANT", control_product_not_constant),
    ("FIRST_POWER_INSTEAD_OF_THE_SQUARE", control_first_power_instead_of_the_square),
    ("BUDGET_SURVIVES_PAST_THE_WALL", control_budget_survives_past_the_wall),
    ("WALL_ALREADY_AT_THE_SLICE", control_wall_already_at_the_slice),
    ("RECEIPT_ALPHA_NOT_REPRODUCED", control_receipt_alpha_not_reproduced),
    ("LEADING_TERM_IS_NEGLIGIBLE", control_leading_term_is_negligible),
    ("BISECTION_OFF_BY_ONE", control_bisection_off_by_one),
)


def main():
    out = []
    out.append("REVIEW120|seed=%d|beta=%d/%d|separation=%d|levels=%d|constant=%d|budget=%d/%d|grid=%d"
               % (SEED, BETA[0], BETA[1], SEPARATION, LEVELS, CONSTANT, BUDGET[0], BUDGET[1], GRID))
    products = d1_constant_product(out)
    d1_the_leading_term(out)
    d2_wall(out)
    d3_law(out, products)
    d4_withdrawal(out)
    rejected = 0
    for name, f in CONTROLS:
        need(rejects(f), "the control %s was not rejected" % name)
        rejected += 1
        out.append("CONTROL|%s|REJECTED" % name)
    out.append("REVIEW120|controls=%d|all_rejected=YES" % rejected)
    out.append("REVIEW120|alpha_squared_times_N=CONSTANT|budget_empty_from_N=3780"
               "|law=N_TO_THE_MINUS_ONE_HALF|review_105_headline=WITHDRAWN")
    for line in out:
        print(line)


if __name__ == "__main__":
    main()
