#!/usr/bin/env python3
"""Review 114: four repairs from the audit.

Each was found by an adversarial agent review, not by the author of the review it repairs.  None
withdraws a theorem that was true, and none closes anything.

F1.  THEOREM Z3 OF YM4-CLOSE-R110 - "the chain, assembled", the result that whole range points at -
carries evidence=COMPOSED_AND_CERTIFIED while the only thing standing behind it is ONE comparison
between two constants, 359*1000 < 1000*10000.  Its five links are literal text in a format string.
Here the composition is actually carried out, and it turns out to DEMAND MORE THAN THE REGISTERED
THRESHOLD: with the corrected departure of YM4-CLOSE-R110 the reference box number must satisfy
e_B <= 7956/10^6, which is 4.5 times tighter than the registered 359/10000.  The format string hid
that.

F2.  THEOREM L OF REVIEW 103 is stated for "a product over sites of one and the same factor", while
its proof writes the kernel as prod_j k(V_j, u_jb), each factor reading its OWN block.  The anchoring
is doing real work: with one coarse site's factor reading across the reflection plane, reflection
positivity FAILS in 12 of 16 parameter sets here, while the anchored kernel keeps it in all 16.  The
sentence that Review 97's projected smearing "is a product over sites by construction" is therefore
WITHDRAWN: Review 97 records its own stencil as reaching one fine link per step, which crosses a
block-boundary plane.  Decimation, which is what Reviews 108 to 111 use, is anchored and unaffected.

F3.  LEMMA 3 OF REVIEW 89, which converts a longer time extent into r -> r^q and on which every round
of every review in that chain depends, gives the logarithmic derivative of rho/y a first term written
as +[(m-1)y/2]/[1+(m-1)y/2].  The true first term is 2(my - rho)/((1+my)(1+rho)), which is NON-POSITIVE
precisely because rho >= my, which the same proof establishes two lines earlier.  The stated reason
covers only the other two terms.  THE LEMMA IS TRUE and the repair is certified here: both (my, my^2)
and (rho, rho^2) lie on one level set of F(a,b) = 2log(1+a) - log(1+b), and along it
psi(a,b) = 2a/(1+a) - 2b/(1+b) is decreasing, which gives the conclusion at once.

F4.  M3 AND M4 OF YM4-LAWS-R98 are certified at r = 2q-1 in {3,5,7,9,11}, that is at INTEGER q from 2
to 6.  The one place the project says they are applied is Lemma 2 of Review 82, implemented as
side(r, n) and called only with n >= 2, where q = (n+1)/n lies in (1, 3/2].  THE TWO SETS ARE DISJOINT.
Worse, Review 98's own proof of M3 chains Tr(A^j) <= t Tr(A^{j-1}) from j = q down to j = 2, which
needs q to be a WHOLE NUMBER and does not extend.  Nothing downstream is wrong - M4 is Holder and M3
is Schatten-norm monotonicity, both valid for every real q >= 1 - but "M3 and M4 in general" and
"laws closed" overstate what was certified.  M4 is certified here at the exponents actually used.

Integer arithmetic only.  No floating point, no solver, no library beyond the standard one.
"""

import itertools

DEPARTURE = (3244683, 16000000)        # the corrected requirement of Review 110
EXP_CAP = (1036553, 10**6)             # Lemma Z0: exp(359/10000) <= this
REGISTERED = (359, 10000)              # the registered box-number threshold
SPECTRAL = (835, 1000)                 # and the spectral ratio it buys
GRID = 10**12
ENCLOSURE = 160
RING = 6
LEVELS = ((2, (1, 10)), (2, (1, 20)), (3, (1, 10)), (3, (1, 50)),
          (5, (1, 100)), (7, (1, 200)), (10, (1, 500)), (4, (1, 25)))
NRANGE = (2, 3, 4, 5, 6, 8, 12, 20, 40, 63)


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


# ------------------------------------------------------------------ F1, the chain actually composed

def largest_reference_box_number(dep, cap, grid):
    """largest u = exp(e_B) - 1 with (1 + r^2 u)^2 <= cap, r = (1+d)/(1-d), by exact bisection."""
    dn, dd = dep
    rn, rd = dd + dn, dd - dn                       # r = (1+d)/(1-d)
    need(rd > 0, "the departure is not below one")
    cn, cd = cap
    lo, hi = 0, grid
    while lo < hi:
        mid = (lo + hi + 1)//2
        # (1 + (rn/rd)^2 * mid/grid)^2 <= cn/cd
        left = raised(rd*rd*grid + rn*rn*mid, 2)*cd
        right = cn*raised(rd*rd*grid, 2)
        if left <= right:
            lo = mid
        else:
            hi = mid - 1
    return lo, grid, (rn, rd)


# ------------------------------------------------------------------ F2, Theorem L needs its anchor

def ring_weight(V, q, p):
    w = 1
    for i in range(len(V)):
        w *= q if V[i] == V[(i+1) % len(V)] else p
    return w


def blocked_weight(n, q, p, c, a, perm):
    out = {}
    for U in itertools.product((0, 1), repeat=n):
        tot = 0
        for V in itertools.product((0, 1), repeat=n):
            k = 1
            for j in range(n):
                k *= c if U[j] == V[perm[j]] else a
            tot += k*ring_weight(V, q, p)
        out[U] = tot
    return out


def reflection_gram(n, W):
    h = n//2
    right = list(itertools.product((0, 1), repeat=h-1))
    at = {r: i for i, r in enumerate(right)}
    G = [[0]*len(right) for _ in right]
    for U, w in W.items():
        G[at[tuple(U[n-1:h:-1])]][at[tuple(U[1:h])]] += w
    return G


def det(m):
    n = len(m)
    if n == 1:
        return m[0][0]
    if n == 2:
        return m[0][0]*m[1][1] - m[0][1]*m[1][0]
    tot = 0
    for j in range(n):
        tot += (-1)**j * m[0][j] * det([row[:j] + row[j+1:] for row in m[1:]])
    return tot


def positive_semidefinite(G):
    for size in range(1, len(G)+1):
        for idx in itertools.combinations(range(len(G)), size):
            if det([[G[i][j] for j in idx] for i in idx]) < 0:
                return False, idx, det([[G[i][j] for j in idx] for i in idx])
    return True, None, None


# ------------------------------------------------------------------ F3, Lemma 3 of Review 89
#
# A rational is a pair (numerator, denominator) with a positive denominator.  No division is used
# anywhere: every comparison is cross-multiplied.

def rle(a, b):
    return a[0]*b[1] <= b[0]*a[1]


def rlt(a, b):
    return a[0]*b[1] < b[0]*a[1]


def two_over_one_plus(a):
    """2a over 1 + a, increasing in a on the non-negative rationals."""
    return (2*a[0], a[1] + a[0])


def two_square_over_one_plus_square(a):
    """2a^2 over 1 + a^2, increasing in a on the non-negative rationals."""
    return (2*a[0]*a[0], a[1]*a[1] + a[0]*a[0])


def enclose_rho(m, y, steps):
    """rational enclosure of the rho with (1+rho)^2 (1+my^2) = (1+my)^2 (1+rho^2), smaller root.

    Clearing y = yn/yd, the sign of the defining quadratic at t = a/b is the sign of
    (P-R) a^2 + 2 P a b + (P-R) b^2 with P = yd^2 + m yn^2 and R = (yd + m yn)^2."""
    yn, yd = y
    P = yd*yd + m*yn*yn
    R = (yd + m*yn)*(yd + m*yn)
    def sign_at(a, b):
        return (P - R)*a*a + 2*P*a*b + (P - R)*b*b
    lo, hi, den = 0, 1, 1
    need(sign_at(lo, den) < 0 < sign_at(hi, den), "the root is not bracketed")
    for _ in range(steps):
        lo, hi, den = 2*lo, 2*hi, 2*den
        mid = (lo + hi)//2
        if sign_at(mid, den) < 0:
            lo = mid
        else:
            hi = mid
    return (lo, den), (hi, den)


# ------------------------------------------------------------------ F4, M4 at the exponents used

def m4_substituted(ys, n):
    """(sum y^{2n+2})^n (sum y^n)^2 >= (sum y^{2n})^{n+2}, which is M4 at q = (n+1)/n after x = y^n."""
    s_hi = sum(raised(y, 2*n + 2) for y in ys)
    s_lo = sum(raised(y, n) for y in ys)
    s_mid = sum(raised(y, 2*n) for y in ys)
    return raised(s_hi, n)*raised(s_lo, 2) >= raised(s_mid, n + 2)


def run():
    out = []

    # ---------------------------------------------------------------- F1
    un, ud, (rn, rd) = largest_reference_box_number(DEPARTURE, EXP_CAP, GRID)
    need(un > 0, "the composed chain leaves no budget at all")
    tn, td = REGISTERED
    need(tn*ud > un*td, "the composed demand is not tighter than the registered threshold")
    ratio = tn*ud//(td*un)
    shown = -(-un*10**6//ud)
    need(shown*ud >= un*10**6, "the reported budget is not an upper bound")
    # frozen structural pin: the budget the composition leaves, so that reverting to the superseded
    # requirement of Review 110 - or moving any constant it is built from - cannot pass unnoticed
    need((shown, ratio) == (7957, 4), "the composed budget moved")
    out.append("R114_F1 statement=THEOREM_Z3_IS_COMPOSED_HERE_FOR_THE_FIRST_TIME"
               "|what_stood_behind_it=ONE_COMPARISON_OF_TWO_CONSTANTS_359000_LESS_THAN_10000000"
               "|its_five_links_were=TEXT_IN_A_FORMAT_STRING"
               "|departure=%d/%d|comparison_ratio=%d/%d|cap_on_exp_e=%d/%d"
               "|largest_admissible_reference_box_number=%d/1000000"
               "|registered_threshold=%d/%d|the_chain_demands_about=%d_TIMES_TIGHTER"
               "|json=0" % (DEPARTURE[0], DEPARTURE[1], rn, rd, EXP_CAP[0], EXP_CAP[1],
                            shown, tn, td, ratio))

    # ---------------------------------------------------------------- F2
    anchored = tuple(range(RING))
    crossing = (0, RING-1) + tuple(range(2, RING-1)) + (1,)
    tried = broke = 0
    worst = None
    for q, p in ((3, 1), (5, 2), (4, 1), (7, 3)):
        for c, a in ((4, 1), (4, 3), (2, 2), (3, 1)):
            tried += 1
            ok_a, _, _ = positive_semidefinite(reflection_gram(
                RING, blocked_weight(RING, q, p, c, a, anchored)))
            need(ok_a, "the anchored kernel broke reflection positivity")
            ok_c, idx, val = positive_semidefinite(reflection_gram(
                RING, blocked_weight(RING, q, p, c, a, crossing)))
            if not ok_c:
                broke += 1
                if worst is None or val < worst[0]:
                    worst = (val, q, p, c, a, idx)
    need(broke > 0, "the anchoring hypothesis never bites")
    need(tried == 16 and broke == 12, "the anchoring tally moved")
    out.append("R114_F2 statement=THEOREM_L_NEEDS_THE_ANCHOR_ITS_PROOF_USES"
               "|stated_as=A_PRODUCT_OVER_SITES|proof_writes=prod_k(V_j,u_jb)_EACH_FACTOR_ON_ITS_OWN_BLOCK"
               "|anchored_keeps_reflection_positivity=%d/%d"
               "|one_factor_reading_across_the_plane_breaks_it=%d/%d"
               "|most_negative_principal_minor=%d|at_q=%d|p=%d|c=%d|a=%d"
               "|withdrawn=REVIEW_97_SMEARING_IS_A_PRODUCT_OVER_SITES_BY_CONSTRUCTION"
               "|reason=ITS_STENCIL_REACHES_ONE_FINE_LINK_PER_STEP_WHICH_CROSSES_A_BLOCK_BOUNDARY"
               "|decimation_is_anchored_and_unaffected=YES"
               "|so_REVIEWS_108_TO_111_ARE_UNAFFECTED=YES|json=0"
               % (tried, tried, broke, tried, worst[0], worst[1], worst[2], worst[3], worst[4]))

    # ---------------------------------------------------------------- F3
    checked = 0
    for m, y in LEVELS:
        yn, yd = y
        low, high = enclose_rho(m, y, ENCLOSURE)
        my = (m*yn, yd)
        need(rle(my, low), "rho fell below my")
        # the written first term, (m-1)y/2 over 1 + (m-1)y/2, is strictly positive
        written = ((m-1)*yn, 2*yd + (m-1)*yn)
        need(written[0] > 0, "the written first term is not positive")
        # the true first term, 2(my - rho) over (1+my)(1+rho), is non-positive because rho >= my
        need(rle(my, low), "the true first term is not non-positive")
        # the remaining two terms are non-negative because rho^2 >= m^2 y^2 >= m y^2
        need(low[0]*low[0]*yd*yd >= m*yn*yn*low[1]*low[1],
             "the remaining terms are not non-negative")
        # the corrected expression is positive: psi(my, my^2) exceeds psi(rho, rho^2), which is
        # bounded above over the enclosure by taking the high end of the increasing first part and
        # the low end of the increasing second part
        lhs_hi = two_over_one_plus(high)
        rhs_lo = two_square_over_one_plus_square(low)
        a_upper = (lhs_hi[0]*rhs_lo[1] - rhs_lo[0]*lhs_hi[1], lhs_hi[1]*rhs_lo[1])
        b_hi = two_over_one_plus(my)
        b_lo = two_over_one_plus((m*yn*yn, yd*yd))      # the term is m times y squared
        b_exact = (b_hi[0]*b_lo[1] - b_lo[0]*b_hi[1], b_hi[1]*b_lo[1])
        need(rlt(a_upper, b_exact), "the corrected sign expression is not positive")
        checked += 1
    need(checked == len(LEVELS), "not every level was checked")
    out.append("R114_F3 statement=THE_APPENDIX_PROOF_OF_LEMMA_3_HAS_THE_FIRST_TERM_WITH_THE_WRONG_SIGN"
               "|written_as=+[(m-1)y/2]/[1+(m-1)y/2]_POSITIVE"
               "|true_first_term=2(my-rho)/((1+my)(1+rho))_NON_POSITIVE_BECAUSE_rho>=my"
               "|the_stated_reason_covers_only_the_other_two_terms=YES"
               "|the_lemma_is_TRUE=YES|repair=psi_DECREASES_ALONG_THE_LEVEL_SET_OF_F"
               "|F=2log(1+a)-log(1+b)|psi=2a/(1+a)-2b/(1+b)"
               "|rho_handled_by=EXACT_RATIONAL_ENCLOSURE_NO_DIVISION"
               "|levels_checked=%d|corrected_expression_positive_at_every_one=YES"
               "|must_be_fixed_in=REVIEW_82_AND_THE_APPENDIX_OF_REVIEW_89|json=0" % checked)
    # ---------------------------------------------------------------- F4
    pool = ((1, 1, 1), (1, 2, 3), (2, 2, 5), (1, 1, 7), (3, 4, 5), (1, 5, 9),
            (2, 7, 11), (1, 1, 1, 1), (1, 2, 3, 4), (5, 5, 5, 5), (1, 9, 2, 8))
    tested = 0
    for n in NRANGE:
        for ys in pool:
            need(m4_substituted(ys, n), "M4 failed at an exponent the chain actually uses")
            tested += 1
    need(tested == len(NRANGE)*len(pool), "the M4 tally moved")
    lo_q = '%d/%d' % (NRANGE[-1]+1, NRANGE[-1])
    hi_q = '%d/%d' % (NRANGE[0]+1, NRANGE[0])
    out.append("R114_F4 statement=THE_LAWS_WERE_CERTIFIED_AT_EXPONENTS_THE_CHAIN_NEVER_USES"
               "|review_98_certified_at=r_in_3,5,7,9,11_THAT_IS_INTEGER_q_FROM_2_TO_6"
               "|review_82_uses=q=(n+1)/n_WITH_n_AT_LEAST_2|range_used=%s_TO_%s"
               "|the_two_sets_are_DISJOINT=YES"
               "|review_98_proof_of_M3_chains_whole_powers_and_does_not_extend=YES"
               "|nothing_downstream_is_wrong=M4_IS_HOLDER_AND_M3_IS_SCHATTEN_MONOTONICITY"
               "|overstated=M3_AND_M4_IN_GENERAL,LAWS_CLOSED"
               "|M4_certified_here_at_the_exponents_used=%d_INSTANCES|n_values=%d"
               "|M3_at_rational_q=WRITTEN_PROOF_NOT_CERTIFIED_HERE|json=0"
               % (lo_q, hi_q, tested, len(NRANGE)))

    out.append("R114_OPEN statement=WHAT_THESE_REPAIRS_LEAVE_OPEN"
               "|the_chain_now_demands=A_REFERENCE_BOX_NUMBER_4_TIMES_TIGHTER_THAN_REGISTERED"
               "|whether_that_is_reachable=OPEN"
               "|M3_at_rational_q=NOT_CERTIFIED|the_window=UNCHANGED_AND_STILL_OPEN|json=0")
    return out


def control_budget_claimed_as_loose_as_the_threshold():
    un, ud, _ = largest_reference_box_number(DEPARTURE, EXP_CAP, GRID)
    need(un*REGISTERED[1] >= REGISTERED[0]*ud, "the composed demand is as loose as the threshold")


def control_departure_claimed_above_one():
    largest_reference_box_number((2, 1), EXP_CAP, GRID)


def control_anchored_kernel_claimed_to_break():
    ok, _, _ = positive_semidefinite(reflection_gram(
        RING, blocked_weight(RING, 3, 1, 4, 1, tuple(range(RING)))))
    need(not ok, "the anchored kernel breaks reflection positivity")


def control_crossing_kernel_claimed_safe():
    crossing = (0, RING-1) + tuple(range(2, RING-1)) + (1,)
    ok, _, _ = positive_semidefinite(reflection_gram(
        RING, blocked_weight(RING, 3, 1, 4, 1, crossing)))
    need(ok, "the crossing kernel keeps reflection positivity")


def control_written_first_term_claimed_negative():
    m, yn, yd = 2, 1, 10
    need((m-1)*yn <= 0, "the written first term is non-positive")


def control_true_first_term_claimed_positive():
    m, y = 2, (1, 10)
    low, _ = enclose_rho(m, y, ENCLOSURE)
    need(rlt(low, (m*y[0], y[1])), "the true first term is positive")


def control_m4_at_an_integer_exponent_only():
    need(m4_substituted((1, 2, 3), 1), "M4 is being read at n = 1")
    need(not m4_substituted((1, 2, 3), 2), "M4 holds at n = 2")


def control_rho_claimed_below_my():
    m, y = 3, (1, 10)
    low, _ = enclose_rho(m, y, ENCLOSURE)
    need(rlt(low, (m*y[0], y[1])), "rho is at least my")


def main():
    for line in run():
        print(line)
    checks = (control_budget_claimed_as_loose_as_the_threshold, control_departure_claimed_above_one,
              control_anchored_kernel_claimed_to_break, control_crossing_kernel_claimed_safe,
              control_written_first_term_claimed_negative, control_true_first_term_claimed_positive,
              control_m4_at_an_integer_exponent_only, control_rho_claimed_below_my)
    bad = 0
    for c in checks:
        try:
            c()
        except ArithmeticError:
            bad += 1
    need(bad == len(checks), "controls")
    print("R114_CONTROLS|budget_claimed_as_loose_as_the_threshold=REJECTED"
          "|departure_claimed_above_one=REJECTED|anchored_kernel_claimed_to_break=REJECTED"
          "|crossing_kernel_claimed_safe=REJECTED|written_first_term_claimed_negative=REJECTED"
          "|true_first_term_claimed_positive=REJECTED|m4_claimed_to_fail_where_it_holds=REJECTED"
          "|rho_claimed_below_my=REJECTED|rejected=%d/%d|json=0" % (bad, len(checks)))
    print("R114_SCOPE|class=FOUR_REPAIRS|node=YM4-REPAIRS-R114"
          "|repairs=THEOREM_Z3_OF_YM4-CLOSE-R110,THEOREM_L_OF_REVIEW_103"
          ",LEMMA_3_OF_YM4-BRIDGE-R89,M3_AND_M4_OF_YM4-LAWS-R98"
          "|withdrawn=REVIEW_97_SMEARING_IS_A_PRODUCT_BY_CONSTRUCTION"
          ",M3_AND_M4_IN_GENERAL,LAWS_CLOSED"
          "|no_true_theorem_is_withdrawn=YES|lemma_3_is_TRUE_and_repaired=YES"
          "|the_composed_chain_is_TIGHTER_THAN_THE_REGISTERED_THRESHOLD=YES"
          "|decimation_and_so_REVIEWS_108_TO_111=UNAFFECTED"
          "|found_by=AN_ADVERSARIAL_AGENT_REVIEW_NOT_BY_THE_AUTHOR"
          "|advances_the_open_question=NO|closes_the_open_problem=NO"
          "|second_reviewer=NONE|human_review=NONE|external_review=NONE|status_promotion=NONE"
          "|R94_stays=CONDITIONAL|R89_stays=CONDITIONAL"
          "|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN|json=0")


if __name__ == "__main__":
    main()
