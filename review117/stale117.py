#!/usr/bin/env python3
"""Review 117: four receipts that do not match what they certify.

A HOUSEKEEPING CORRECTION, the last of the audit's open items.  It withdraws no theorem, changes no
conclusion, and closes nothing.  Every defect here is in what a receipt or a note SAYS about a result,
not in the result.

J1.  Review 110 corrected the budget of Reviews 105 and 106 from 4436565 to 4244683 millionths, and so
the requirement on one blocking step from 3436565 to 3244683 over sixteen million.  IT APPLIED THE
CORRECTION FORWARD ONLY.  Reviews 108 and 109 still carry ALPHA = 4436565/10^6 in their programs and
their FROZEN RECEIPTS, and derive the superseded requirement from it, so two certificates still
measure themselves against a target that has been withdrawn.  Nothing fails: the departures those
reviews actually publish clear the CORRECTED requirement with room to spare, and the smallest headroom
over all of them is reported below.  What is wrong is the target they name.

J2.  Theorem S of Review 105 bounds a sum over excitation levels, and the program sums only to
LEVELS = 4 with NOTHING BOUNDING THE TAIL.  There are at most N = 192 plaquettes, so the honest sum
runs to m = N.  Summed that far the bound still holds, AND THE LARGEST ADMISSIBLE ALPHA IS UNCHANGED TO
THE GRID UNIT - the series has converged by m = 8, and the whole tail beyond m = 4 costs about one part
in a billion of the slack.  The truncation was harmless; it was simply never bounded.  An explicit tail
majorant is supplied here, so it is certified rather than assumed.

J3.  Section 5 of Review 91 quotes reach91.py as giving x <= 0.006873 on its last cell.  The frozen
receipt's last cell gives 6886540/10^9.  The quoted figure is TIGHTER than the certificate it cites by
about fourteen parts in a million - a displayed upper bound claiming more than was proved.

J4.  The evidence table of Review 85 describes recon85.py as giving "the same numbers from separate
code".  It does not: the largest exp(e2)-1 it reports is 41434071/10^9 where reach85.py's receipt gives
41584/10^6.  The file's own targets document already records that they differ; only the table says
otherwise.

Integer arithmetic only.  No floating point, no division, no rational-number library, no solver.
"""

LINKS = 4
MAXLEVEL = 4
PUBLISHED_ALPHA = (4436565, 1000000)      # Reviews 105, 108 and 109 as frozen
CORRECTED_ALPHA = (4244683, 1000000)      # Review 110
SLICE = 192                                # N, the plaquettes of the side-four slice
BETA = (1, 439)
SEP = 2
GRID = 1000000
BUDGET = (19803, 1000000)
LEVELS = 4

# the departures Reviews 108 and 109 actually publish, read from their frozen receipts
R108_DEPARTURES = (3, 14, 205, 504, 1635, 9131)
R108_GRID = 1000000
R109_DEPARTURES = (255152758020094, 8340331481993424, 16082311630685963,
                   873631630913372389, 32589132086343425820)
R109_GRID = 1000000000000000000000000000000

R91_QUOTED = (6873, 1000000)               # Review 91, section 5
R91_CERTIFIED = (6886540, 1000000000)      # the last cell of reach91.hbp
R85_RECON = (41434071, 1000000000)         # recon85.hbp
R85_REACH = (41584, 1000000)               # the largest cell of reach85.hbp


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
    for k in range(2, n+1):
        out *= k
    return out


def rle(a, b):
    return a[0]*b[1] <= b[0]*a[1]


def rlt(a, b):
    return a[0]*b[1] < b[0]*a[1]


# ------------------------------------------------------------------ J1

def requirement(alpha):
    """eps <= (alpha - 1) / (LINKS * MAXLEVEL), the derivation Reviews 108 and 109 use."""
    return alpha[0] - alpha[1], alpha[1]*LINKS*MAXLEVEL


# ------------------------------------------------------------------ J2

def level_sum(c, n, an, ad, bn, bd, t, mmax):
    """C sum_{m=1}^{mmax} (n^m/m!) (alpha beta)^{t m}, exactly, as one fraction."""
    w = raised(an*bn, t)
    z = raised(ad*bd, t)
    top = factorial(mmax)
    un = 0
    for m in range(1, mmax+1):
        un += c*raised(n, m)*raised(w, m)*(top//factorial(m))*raised(z, mmax-m)
    return un, top*raised(z, mmax)


def tail_majorant(n, an, ad, bn, bd, t, mmax):
    """sum_{m>mmax} (n x)^m / m!  <=  (n x)^(mmax+1) / (mmax+1)! * (mmax+2)/(mmax+2 - n x),

    valid when n x < mmax + 2.  Here x = (alpha beta)^t, so n x = n (an bn)^t / (ad bd)^t."""
    wn = raised(an*bn, t)*n
    wd = raised(ad*bd, t)
    need(wn*1 < (mmax + 2)*wd, "the majorant's ratio test fails")
    k = mmax + 1
    num = raised(wn, k)*(mmax + 2)*wd
    den = factorial(k)*raised(wd, k)*((mmax + 2)*wd - wn)
    return num, den


def largest_alpha(c, n, bn, bd, t, mmax, budget, grid):
    """largest alpha = j/grid with the level sum to mmax at most the budget."""
    lo, hi = grid, 64*grid
    need(rle(level_sum(c, n, lo, grid, bn, bd, t, mmax), budget), "the budget is empty at one")
    while lo < hi:
        mid = (lo + hi + 1)//2
        if rle(level_sum(c, n, mid, grid, bn, bd, t, mmax), budget):
            lo = mid
        else:
            hi = mid - 1
    return lo


def run():
    out = []

    # ---------------------------------------------------------------- J1
    pub = requirement(PUBLISHED_ALPHA)
    cor = requirement(CORRECTED_ALPHA)
    need(pub == (3436565, 16000000), "the published requirement is not reproduced")
    need(cor == (3244683, 16000000), "the corrected requirement is not reproduced")
    need(rlt(cor, pub), "the corrected requirement is not tighter")
    worst = None
    counted = 0
    for d in R108_DEPARTURES:
        need(rle((d, R108_GRID), cor), "a Review 108 departure misses the corrected requirement")
        h = cor[0]*R108_GRID//(cor[1]*d)
        worst = h if worst is None or h < worst else worst
        counted += 1
    for d in R109_DEPARTURES:
        need(rle((d, R109_GRID), cor), "a Review 109 departure misses the corrected requirement")
        h = cor[0]*R109_GRID//(cor[1]*d)
        worst = h if worst is None or h < worst else worst
        counted += 1
    need(counted == len(R108_DEPARTURES) + len(R109_DEPARTURES), "not every departure was checked")
    out.append("R117_J1 statement=REVIEW_110_APPLIED_ITS_CORRECTION_FORWARD_ONLY"
               "|reviews_still_carrying_the_superseded_target=108_AND_109"
               "|published_alpha=%d/%d|published_requirement=%d/%d"
               "|corrected_alpha=%d/%d|corrected_requirement=%d/%d|corrected_is_tighter=YES"
               "|published_departures_checked=%d|all_meet_the_corrected_requirement=YES"
               "|smallest_headroom=%d|so_no_conclusion_moves=YES"
               "|what_is_wrong=THE_TARGET_THEY_NAME|json=0"
               % (PUBLISHED_ALPHA[0], PUBLISHED_ALPHA[1], pub[0], pub[1],
                  CORRECTED_ALPHA[0], CORRECTED_ALPHA[1], cor[0], cor[1], counted, worst))

    # ---------------------------------------------------------------- J2
    a = PUBLISHED_ALPHA[0]
    four = level_sum(1, SLICE, a, GRID, BETA[0], BETA[1], SEP, LEVELS)
    full = level_sum(1, SLICE, a, GRID, BETA[0], BETA[1], SEP, SLICE)
    need(rle(four, BUDGET), "the truncated sum misses the budget")
    need(rle(full, BUDGET), "the full sum misses the budget")
    need(rlt(four, full), "the full sum is not larger than the truncated one")
    eight = level_sum(1, SLICE, a, GRID, BETA[0], BETA[1], SEP, 8)
    beyond_eight = (full[0]*eight[1] - eight[0]*full[1], full[1]*eight[1])
    need(beyond_eight[0] >= 0, "the sum fell when levels were added")
    need(beyond_eight[0]*BUDGET[1]*raised(10, 18) <= BUDGET[0]*beyond_eight[1],
         "the series has not settled by level eight")
    whole_tail = (full[0]*four[1] - four[0]*full[1], full[1]*four[1])
    tail_parts = whole_tail[0]*BUDGET[1]*raised(10, 18)//(whole_tail[1]*BUDGET[0])
    tail = tail_majorant(SLICE, a, GRID, BETA[0], BETA[1], SEP, LEVELS)
    exact_tail = (full[0]*four[1] - four[0]*full[1], full[1]*four[1])
    need(rle(exact_tail, tail), "the majorant does not dominate the exact tail")
    need(rle((four[0]*tail[1] + tail[0]*four[1], four[1]*tail[1]), BUDGET),
         "the truncated sum plus the majorant misses the budget")
    resolved = largest_alpha(1, SLICE, BETA[0], BETA[1], SEP, SLICE, BUDGET, GRID)
    need(resolved == a, "the largest admissible alpha moved when the tail was included")
    out.append("R117_J2 statement=THE_LEVEL_SUM_WAS_TRUNCATED_WITHOUT_A_TAIL_BOUND"
               "|summed_to=LEVELS=4|honest_limit=N=%d_PLAQUETTES"
               "|the_bound_still_holds_at_the_full_limit=YES"
               "|the_whole_tail_beyond_level_four_is=%d_PARTS_PER_10^18_OF_THE_BUDGET"
               "|what_lies_beyond_level_eight_is=UNDER_ONE_PART_PER_10^18"
               "|largest_admissible_alpha_with_the_tail=%d|as_published=%d|unchanged=YES"
               "|an_explicit_majorant_is_supplied_and_dominates_the_exact_tail=YES"
               "|the_truncation_was_HARMLESS_but_UNBOUNDED=YES|json=0"
               % (SLICE, tail_parts, resolved, a))

    # ---------------------------------------------------------------- J3
    need(rlt(R91_QUOTED, R91_CERTIFIED), "the quoted bound is not tighter than the certified one")
    gap = R91_CERTIFIED[0]*R91_QUOTED[1] - R91_QUOTED[0]*R91_CERTIFIED[1]
    need(gap > 0, "the two agree")
    out.append("R117_J3 statement=REVIEW_91_QUOTES_A_BOUND_TIGHTER_THAN_ITS_OWN_CERTIFICATE"
               "|quoted_in_section_5=%d/%d|certified_by_the_last_cell=%d/%d"
               "|the_quoted_figure_claims_MORE_than_was_proved=YES"
               "|a_displayed_upper_bound_must_be_rounded_UP=YES|json=0"
               % (R91_QUOTED[0], R91_QUOTED[1], R91_CERTIFIED[0], R91_CERTIFIED[1]))

    # ---------------------------------------------------------------- J4
    need(R85_RECON[0]*R85_REACH[1] != R85_REACH[0]*R85_RECON[1], "the two programs agree")
    need(rlt(R85_RECON, R85_REACH), "the reconstruction is not the smaller of the two")
    out.append("R117_J4 statement=REVIEW_85_EVIDENCE_TABLE_CLAIMS_TWO_PROGRAMS_AGREE_WHEN_THEY_DO_NOT"
               "|table_says=THE_SAME_NUMBERS_FROM_SEPARATE_CODE"
               "|recon85_largest=%d/%d|reach85_largest=%d/%d|they_differ=YES"
               "|the_targets_document_already_records_the_difference=YES"
               "|only_the_table_says_otherwise=YES|json=0"
               % (R85_RECON[0], R85_RECON[1], R85_REACH[0], R85_REACH[1]))

    out.append("R117_J0 statement=EVERY_DEFECT_HERE_IS_IN_WHAT_A_RECEIPT_SAYS_NOT_IN_THE_RESULT"
               "|theorems_withdrawn=NONE|conclusions_changed=NONE"
               "|this_is_the_last_of_the_audit_open_items=YES|json=0")
    return out


def control_corrected_requirement_claimed_looser():
    need(rlt(requirement(PUBLISHED_ALPHA), requirement(CORRECTED_ALPHA)),
         "the corrected requirement is looser")


def control_a_departure_claimed_to_miss():
    cor = requirement(CORRECTED_ALPHA)
    need(not rle((R109_DEPARTURES[-1], R109_GRID), cor), "a departure misses the requirement")


def control_full_sum_claimed_to_miss_the_budget():
    full = level_sum(1, SLICE, PUBLISHED_ALPHA[0], GRID, BETA[0], BETA[1], SEP, SLICE)
    need(not rle(full, BUDGET), "the full sum misses the budget")


def control_tail_claimed_to_change_alpha():
    full = level_sum(1, SLICE, PUBLISHED_ALPHA[0]+1, GRID, BETA[0], BETA[1], SEP, SLICE)
    need(rle(full, BUDGET), "one more grid unit of alpha still fits")


def control_majorant_claimed_not_to_dominate():
    a = PUBLISHED_ALPHA[0]
    four = level_sum(1, SLICE, a, GRID, BETA[0], BETA[1], SEP, LEVELS)
    full = level_sum(1, SLICE, a, GRID, BETA[0], BETA[1], SEP, SLICE)
    tail = tail_majorant(SLICE, a, GRID, BETA[0], BETA[1], SEP, LEVELS)
    exact = (full[0]*four[1] - four[0]*full[1], full[1]*four[1])
    need(rlt(tail, exact), "the majorant fails to dominate")


def control_r91_claimed_consistent():
    need(not rlt(R91_QUOTED, R91_CERTIFIED), "the quoted bound is not tighter")


def control_r85_claimed_to_agree():
    need(R85_RECON[0]*R85_REACH[1] == R85_REACH[0]*R85_RECON[1], "the two programs agree")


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


def main():
    for line in run():
        print(line)
    checks = (control_corrected_requirement_claimed_looser, control_a_departure_claimed_to_miss,
              control_full_sum_claimed_to_miss_the_budget, control_tail_claimed_to_change_alpha,
              control_majorant_claimed_not_to_dominate, control_r91_claimed_consistent,
              control_r85_claimed_to_agree, control_broken_power_helper)
    bad = 0
    for c in checks:
        try:
            c()
        except ArithmeticError:
            bad += 1
    need(bad == len(checks), "controls")
    print("R117_CONTROLS|corrected_requirement_claimed_looser=REJECTED"
          "|a_departure_claimed_to_miss=REJECTED|full_sum_claimed_to_miss_the_budget=REJECTED"
          "|tail_claimed_to_change_alpha=REJECTED|majorant_claimed_not_to_dominate=REJECTED"
          "|r91_claimed_consistent=REJECTED|r85_claimed_to_agree=REJECTED"
          "|broken_power_helper=REJECTED|rejected=%d/%d|json=0" % (bad, len(checks)))
    print("R117_SCOPE|class=HOUSEKEEPING_CORRECTION|node=YM4-STALE-R117"
          "|concerns=YM4-BLOCK-R108,YM4-FOUR-R109,YM4-CLUSTER-R105,REVIEW_91,REVIEW_85"
          "|J1=THE_SUPERSEDED_TARGET_OF_YM4-CLOSE-R110_IS_STILL_NAMED_BY_TWO_REVIEWS"
          "|J2=THE_LEVEL_SUM_WAS_TRUNCATED_WITHOUT_A_TAIL_BOUND_BUT_HARMLESSLY"
          "|J3=A_QUOTED_BOUND_TIGHTER_THAN_ITS_CERTIFICATE"
          "|J4=AN_EVIDENCE_TABLE_CLAIMING_AGREEMENT_THAT_DOES_NOT_HOLD"
          "|theorems_withdrawn=NONE|conclusions_changed=NONE|frozen_receipts_rewritten=NONE"
          "|found_by=AN_ADVERSARIAL_AGENT_REVIEW_NOT_BY_THE_AUTHOR"
          "|last_of_the_audit_open_items=YES"
          "|advances_the_open_question=NO|closes_the_open_problem=NO"
          "|second_reviewer=NONE|human_review=NONE|external_review=NONE|status_promotion=NONE"
          "|R94_stays=CONDITIONAL|R89_stays=CONDITIONAL"
          "|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN|json=0")


if __name__ == "__main__":
    main()
