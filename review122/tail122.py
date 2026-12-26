#!/usr/bin/env python3
"""Review 122: Review 118's allowance corrected, and its open item closed.

Review 118 did two things that need revisiting.  One is an error of mine; the other is a question it
raised and declined to answer, which turns out to have an answer.

  F1  THE ALLOWANCE FIGURE 19 IS WRONG AND IS WITHDRAWN FOR 52.  Review 118 corrected Review 106's factor
      of 340 and Review 116's correction of it to 77, and published "the honest gain at the levels Review
      106 runs is 19".  It is not.  Review 106 sets LEVELS = 3 and loops over range(LEVELS+1), so it runs
      levels 0, 1, 2 and 3; its highest level is THREE and the band width it needs is 3! = 6, not 4! = 24.
      Pairing sigma = 6 with m = 3 -- the same m Review 116 used -- gives 52.  The 19 came from pairing
      4! with a FOUR-level run that Review 106 never performs.  The chain is 340, then 77, then 52.

  F2  THE GRADING IS NOT LOST ABOVE LEVEL FIVE; IT BECOMES A GRADED HEAD AND ONE TAIL BLOCK.  Review 118
      showed the level-m and level-(m+1) bands overlap from m = 6, and concluded that the decomposition is
      unavailable above level five with no replacement supplied.  The replacement is this: the levels
      above the head do not need to be separated FROM EACH OTHER, only from the head.  The whole tail
      lies in (0, beta^(L+1)] and the head's lowest level sits at c_L/c_0, so the tail is one block
      strictly below level L exactly when beta^(L+1) < c_L/c_0 -- which at beta = 1/439 holds to L = 5.
      So levels 0 to 5 are graded individually AND every level above them lies strictly below level 5.
      Both extremes follow from one inequality on the coefficients, c_(a+b) c_0 <= c_a c_b, certified here
      for every pair with a + b at most 192, the plaquette count of the slice.

  F3  THEOREM S DOES NOT NEED THE GRADING ABOVE LEVEL FIVE, SO REVIEW 118'S OPEN ITEM IS CLOSED.  The
      budget of Review 105 is C sum_m (N^m/m!)(alpha beta)^{Tm}, which is sum_m (nx)^m/m! with
      nx = N (alpha beta)^T.  The tail beyond any level is bounded by the majorant of Review 117 WITHOUT
      ANY GRADING AT ALL, and at Review 105's own constants the tail beyond level five is FOUR PARTS IN
      TEN THOUSAND BILLION of the budget.  The budget closes with the tail included at every level
      checked.  A further fact falls out: by Review 120, alpha_max^2 N is constant, and nx is exactly
      alpha^2 N beta^2 at the frozen T = 2, so NX DOES NOT DEPEND ON N -- the tail bound is the same at
      every volume.

  F4  WHAT REMAINS.  Review 118's B2 stands as a FACT about the bands: they do overlap from level six, and
      the model is not graded level by level above five.  What is withdrawn is only the suggestion that
      Theorem S is thereby in trouble.  Nothing here touches the continuum limit, hypothesis (H), or the
      box-number route, and nothing here promotes any status.

Integers only: no floating point, no division except exact floor division, no fractions module, no solver.
Rationals are carried as integer pairs and compared by cross-multiplication."""

SEED = 20261231
BETA = (1, 439)
TRUNCATION = 200
CAP = 192
SLICE = 192
LEVELS_106 = 3
SIGMA_106 = 2
GAIN_BASE = (64, 100)
REPORT = 1000000
PARTS = 10**18

GRID = 1000000
BUDGET = (19803, GRID)
SEPARATION = 2
CONSTANT = 1
RECEIPT_ALPHA = 4436565
RECEIPT_N = 192
COARSE_ALPHA = 8873130
COARSE_N = 48
TAIL_LEVELS = (3, 4, 5)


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


# ------------------------------------------------- F1: the allowance, at the levels Review 106 runs

def single_eps_allowance(bn, bd, sigma, m, cap):
    """Review 116's formula, unchanged; only the sigma and the m it is given change."""
    num = cap*(bd - sigma*bn)
    den = sigma*bn*cap + m*bd
    need(den > 0, "the denominator vanished")
    need(num > 0, "the level gaps are closed before any distortion")
    return (num, den)


def required_sigma(c, n):
    need(n >= 1, "the band width is asked below level one")
    return (raised(c[1], n), raised(c[0], n-1)*c[n])


def f1_allowance(c, out):
    highest = LEVELS_106
    need(highest == 3, "Review 106's highest level is not three")
    sig = required_sigma(c, highest)
    fact = factorial(highest)
    need(rle(sig, (fact, 1)), "the factorial does not cover the band at Review 106's highest level")
    need(rlt((fact-1, 1), sig), "the band at Review 106's highest level is looser than a factorial")
    out.append("F1|review_106_LEVELS=%d|loops_over=range(LEVELS+1)|levels_run=0..%d|highest_level=%d"
               "|band_width_needed=%d_FACTORIAL=%d"
               % (LEVELS_106, highest, highest, highest, fact))
    rows = []
    for sigma, m, label in ((SIGMA_106, LEVELS_106, "review_106_and_116_SIGMA_2"),
                            (fact, LEVELS_106, "HONEST_at_review_106_levels"),
                            (factorial(4), 4, "review_118_published_a_FOUR_level_run")):
        a = single_eps_allowance(BETA[0], BETA[1], sigma, m, SLICE)
        gain = (a[0]*GAIN_BASE[1], a[1]*GAIN_BASE[0])
        rows.append((sigma, m, a, scaled(gain, 1)))
        out.append("F1|sigma=%d|m=%d|allowance_x10^6=%d|gain_over_%d/%d=%d|%s"
                   % (sigma, m, scaled(a, REPORT), GAIN_BASE[0], GAIN_BASE[1], scaled(gain, 1), label))
    need(rows[0][3] == 77, "Review 116's gain is not the 77 it published")
    need(rows[1][3] == 52, "the honest gain at Review 106's levels is not 52")
    need(rows[2][3] == 19, "Review 118's published figure is not the 19 it published")
    need(rows[1][3] > rows[2][3], "the correction does not raise the figure")
    out.append("F1|review_118_claim_honest_gain_at_the_levels_review_106_runs=19|WITHDRAWN"
               "|it_paired_4_FACTORIAL_with_a_FOUR_level_run_review_106_never_performs=YES"
               "|corrected_to=%d|chain=340_THEN_77_THEN_%d" % (rows[1][3], rows[1][3]))
    return rows


# ------------------------------------------------- F2: a graded head and one tail block

def f2_structure(c, out):
    pairs = 0
    for a in range(1, CAP):
        for b in range(a, CAP - a + 1):
            if a + b > CAP:
                break
            need(c[a+b]*c[0] <= c[a]*c[b],
                 "superadditivity fails at a=%d b=%d" % (a, b))
            pairs += 1
    need(pairs > 0, "no pair was checked")
    out.append("F2|coefficient_inequality=c_(a+b)_c_0<=c_a_c_b|pairs_checked=%d"
               "|largest_a_plus_b=%d|truncation=%d|violations=0" % (pairs, CAP, TRUNCATION))
    for n in range(2, CAP+1):
        need(c[n]*c[0] <= c[n-1]*c[1], "the b=1 case fails at n=%d" % n)
    out.append("F2|corollary_SPREAD_IS_THE_MAXIMUM|c_n_c_0^(n-1)<=c_1^n_BY_INDUCTION_FROM_b=1"
               "|every_level_m_configuration_has_eigenvalue_at_most=BETA^m|levels_covered=1..%d" % CAP)
    out.append("F2|corollary_SINGLE_PART_IS_THE_MINIMUM|MERGING_TWO_PARTS_LOWERS_THE_PRODUCT"
               "|bottom_of_level_L=c_L/c_0")
    best = None
    for L in range(1, CAP):
        tail_top = (raised(c[1], L+1), raised(c[0], L+1))
        head_low = (c[L], c[0])
        clear = rlt(tail_top, head_low)
        shorthand = factorial(L)*BETA[0] < BETA[1]
        need(clear == shorthand, "the exact tail test and L! beta < 1 disagree at L=%d" % L)
        if clear:
            best = L
        elif best is not None:
            break
    need(best == 5, "the tail block does not separate up to level five")
    out.append("F2|tail_block_strictly_below_level_L_iff=BETA^(L+1)<c_L/c_0|equivalently=L_FACTORIAL_BETA<1"
               "|largest_such_L=%d|beta=%d/%d" % (best, BETA[0], BETA[1]))
    out.append("F2|STRUCTURE|levels_0..%d=GRADED_INDIVIDUALLY|levels_%d_and_above=ONE_BLOCK_STRICTLY_BELOW_LEVEL_%d"
               % (best, best+1, best))
    margin_top = (raised(c[1], LEVELS_106+1), raised(c[0], LEVELS_106+1))
    margin_low = (c[LEVELS_106], c[0])
    need(rlt(margin_top, margin_low), "Review 106's own range has no tail block")
    ratio = (margin_low[0]*margin_top[1], margin_low[1]*margin_top[0])
    out.append("F2|at_review_106_own_highest_level=%d|tail_block_below_it=YES"
               "|head_bottom_over_tail_top=%d|room=AMPLE"
               % (LEVELS_106, scaled(ratio, 1)))
    return best


# ------------------------------------------------- F3: the tail's weight in Theorem S

def nx_pair(n, alpha_num):
    """N (alpha beta)^T as an exact integer pair, with alpha = alpha_num/GRID."""
    return (n*raised(alpha_num*BETA[0], SEPARATION), raised(GRID*BETA[1], SEPARATION))


def partial_sum(nx, lo, hi):
    """C sum_{m=lo}^{hi} (nx)^m / m!, exactly."""
    top = factorial(hi)
    total = 0
    for m in range(lo, hi+1):
        total += CONSTANT*raised(nx[0], m)*(top//factorial(m))*raised(nx[1], hi-m)
    return total, top*raised(nx[1], hi)


def tail_majorant(nx, m_max):
    """sum_{m>m_max} (nx)^m/m!  <=  (nx)^(M+1)/(M+1)! * (M+2)/(M+2-nx),  for nx < M+2.

    Review 117's J2 majorant, unchanged.  It uses NO property of the level decomposition."""
    need(nx[0] < (m_max + 2)*nx[1], "the majorant's ratio test fails")
    k = m_max + 1
    num = CONSTANT*raised(nx[0], k)*(m_max + 2)*nx[1]
    den = factorial(k)*raised(nx[1], k)*((m_max + 2)*nx[1] - nx[0])
    return num, den


def f3_budget(out, head):
    nx = nx_pair(RECEIPT_N, RECEIPT_ALPHA)
    out.append("F3|nx=N_times_(alpha_beta)^T|at_N=%d_alpha=%d/10^6|nx_x10^6=%d|budget_x10^6=%d"
               % (RECEIPT_N, RECEIPT_ALPHA, scaled(nx, REPORT), BUDGET[0]))
    coarse = nx_pair(COARSE_N, COARSE_ALPHA)
    drift = (abs(coarse[0]*nx[1] - nx[0]*coarse[1]), nx[1]*coarse[1])
    need(rlt(drift, (1, REPORT)), "nx moves with the volume")
    out.append("F3|nx_at_N=%d_equals_nx_at_N=%d_to_within_1_part_in_10^6=YES"
               "|because_alpha^2_N_is_constant_by_review_120|tail_bound_is_VOLUME_INDEPENDENT=YES"
               % (COARSE_N, RECEIPT_N))
    for L in TAIL_LEVELS:
        head_sum = partial_sum(nx, 1, L)
        tail = tail_majorant(nx, L)
        total = (head_sum[0]*tail[1] + tail[0]*head_sum[1], head_sum[1]*tail[1])
        need(rle(total, BUDGET), "the budget fails at L=%d with the tail included" % L)
        share = (tail[0]*BUDGET[1], tail[1]*BUDGET[0])
        out.append("F3|L=%d|levels_1..L_x10^6=%d|tail_bound_parts_per_10^18_of_budget=%d"
                   "|budget_holds_with_the_tail=YES"
                   % (L, scaled(head_sum, REPORT), scaled(share, PARTS)))
    tail_head = tail_majorant(nx, head)
    share_head = (tail_head[0]*BUDGET[1], tail_head[1]*BUDGET[0])
    need(rlt(share_head, (1, REPORT)), "the tail beyond the graded head is not negligible")
    out.append("F3|tail_beyond_the_graded_head_level_%d|parts_per_10^18_of_budget=%d"
               "|uses_the_level_decomposition=NO|uses_only_the_majorant=YES"
               % (head, scaled(share_head, PARTS)))
    out.append("F3|review_118_B2_open_item_theorem_S_level_sum_above_level_five=CLOSED"
               "|reason=THE_TAIL_IS_BOUNDED_WITHOUT_ANY_GRADING_AND_IS_NEGLIGIBLE")


# ------------------------------------------------- F4: what remains

def f4_remains(out, head):
    out.append("F4|review_118_B2_FACT_the_bands_overlap_from_level_6=STANDS"
               "|the_model_is_not_graded_level_by_level_above_level_%d=STANDS" % head)
    out.append("F4|what_is_withdrawn_is_only=THE_SUGGESTION_THAT_THEOREM_S_IS_THEREBY_IN_TROUBLE")
    out.append("F4|continuum_limit=UNTOUCHED|hypothesis_H=UNTOUCHED|box_number_route=UNTOUCHED"
               "|status_promotion=NONE|continuum_mass_gap=OPEN")


# ------------------------------------------------- negative controls

def rejects(f):
    try:
        f()
    except ArithmeticError:
        return True
    return False


def control_review_118_figure_was_right():
    """claiming 19 is the gain at Review 106's levels: the pairing must reject it."""
    a = single_eps_allowance(BETA[0], BETA[1], factorial(LEVELS_106), LEVELS_106, SLICE)
    gain = (a[0]*GAIN_BASE[1], a[1]*GAIN_BASE[0])
    need(scaled(gain, 1) == 19, "the gain at Review 106's own levels is not 19")


def control_band_width_from_a_level_not_run():
    """claiming Review 106 runs four levels: its own constant must reject it."""
    need(LEVELS_106 == 4, "Review 106 does not run to level four")


def control_superadditivity_reversed(c):
    """claiming the merged coefficient is the larger: the pair test must reject it."""
    need(c[2]*c[0] >= c[1]*c[1], "merging two parts does not lower the product")


def control_tail_separates_everywhere(c):
    """claiming the tail block sits below every level: level six must reject it."""
    for L in range(1, 9):
        need(rlt((raised(c[1], L+1), raised(c[0], L+1)), (c[L], c[0])),
             "the tail reaches level %d" % L)


def control_head_reaches_level_six(c):
    """claiming the graded head runs to level six: the exact test must reject it."""
    L = 6
    need(rlt((raised(c[1], L+1), raised(c[0], L+1)), (c[L], c[0])),
         "the tail is not strictly below level six")


def control_tail_needs_the_grading():
    """claiming the majorant fails its ratio test at the head: it must reject the claim."""
    nx = nx_pair(RECEIPT_N, RECEIPT_ALPHA)
    need(nx[0] >= 7*nx[1], "the majorant's ratio test passes without any grading")


def control_nx_moves_with_the_volume():
    """claiming nx depends on N: the two volumes must reject it."""
    nx = nx_pair(RECEIPT_N, RECEIPT_ALPHA)
    coarse = nx_pair(COARSE_N, COARSE_ALPHA)
    drift = (abs(coarse[0]*nx[1] - nx[0]*coarse[1]), nx[1]*coarse[1])
    need(not rlt(drift, (1, REPORT)), "nx is the same at both volumes")


def control_budget_fails_with_the_tail():
    """claiming the tail breaks the budget: the sum must reject it."""
    nx = nx_pair(RECEIPT_N, RECEIPT_ALPHA)
    head_sum = partial_sum(nx, 1, 5)
    tail = tail_majorant(nx, 5)
    total = (head_sum[0]*tail[1] + tail[0]*head_sum[1], head_sum[1]*tail[1])
    need(not rle(total, BUDGET), "the budget holds with the tail included")


def main():
    out = []
    out.append("REVIEW122|seed=%d|beta=%d/%d|truncation=%d|levels_certified_to=%d"
               % (SEED, BETA[0], BETA[1], TRUNCATION, CAP))
    c = [coefficient(BETA[0], BETA[1], n, TRUNCATION) for n in range(CAP+1)]
    need(all(x > 0 for x in c), "a character coefficient is not positive")
    f1_allowance(c, out)
    head = f2_structure(c, out)
    f3_budget(out, head)
    f4_remains(out, head)
    rejected = 0
    controls = (
        ("REVIEW_118_FIGURE_WAS_RIGHT", control_review_118_figure_was_right),
        ("BAND_WIDTH_FROM_A_LEVEL_NOT_RUN", control_band_width_from_a_level_not_run),
        ("SUPERADDITIVITY_REVERSED", lambda: control_superadditivity_reversed(c)),
        ("TAIL_SEPARATES_EVERYWHERE", lambda: control_tail_separates_everywhere(c)),
        ("HEAD_REACHES_LEVEL_SIX", lambda: control_head_reaches_level_six(c)),
        ("TAIL_NEEDS_THE_GRADING", control_tail_needs_the_grading),
        ("NX_MOVES_WITH_THE_VOLUME", control_nx_moves_with_the_volume),
        ("BUDGET_FAILS_WITH_THE_TAIL", control_budget_fails_with_the_tail),
    )
    for name, f in controls:
        need(rejects(f), "the control %s was not rejected" % name)
        rejected += 1
        out.append("CONTROL|%s|REJECTED" % name)
    out.append("REVIEW122|controls=%d|all_rejected=YES" % rejected)
    out.append("REVIEW122|review_118_gain_19=WITHDRAWN_FOR_52|structure=GRADED_HEAD_0..5_PLUS_ONE_TAIL_BLOCK"
               "|review_118_B2_open_item=CLOSED|theorems_moved=NONE")
    for line in out:
        print(line)


if __name__ == "__main__":
    main()
