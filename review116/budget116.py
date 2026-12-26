#!/usr/bin/env python3
"""Review 116: Lemma V1 of Review 106, corrected.

A CORRECTION.  It takes nothing back from Theorem V0, Theorem V or Lemma V2 of Review 106, and nothing
from any other review.  It closes nothing.  The error was found by an adversarial agent review, not by
the author of Review 106, and it is the OLDEST of the audit's findings to be repaired.

Lemma V1 states the condition in which the number of plaquettes survives:

    sigma beta (1 + c M eps)  <  1 - c m eps

and reports the largest admissible c M eps.  Both occurrences are the same distortion counted over
different sets: c M eps extensively, over M = SLICE = 192 plaquettes, and c m eps over m = LEVELS = 3
levels.  They are therefore proportional, with a FIXED ratio M/m = 64, and a solution must move them
together.

H1.  THE PROGRAM DOES NOT.  It bisects the left-hand c M eps as a free variable while the right-hand
c m eps stays frozen at the instance value c*LEVELS*EPS = 3/1000.  The answer it returns, 217841499
millionths, therefore asserts a left-hand distortion more than a thousand times the right-hand one it
was solved against, though the two are locked at 64.

H2.  THE REPORTED VALUE IS ABOVE A CEILING THAT HOLDS AT EVERY COUPLING.  Solved with one eps the
condition gives c M eps < M (1 - sigma beta) / (sigma beta M + m), which rises to M/m = 64 as beta
falls to zero and never reaches it.  The reported 217.8 exceeds 64, so it was unattainable at ANY
coupling, not merely at the model's.

H3.  The defensible values are 27968/567, about 49.33, at the model coupling 1/439, and 56/9, about
6.22, at the instance coupling 1/16.

H4.  THE GAIN IS REAL AND REMAINS LARGE.  Against the old triangle-inequality allowance of 64/100 the
corrected figure is a factor of about SEVENTY-SEVEN, where Review 106 reported about THREE HUNDRED AND
FORTY.  Under the strictly symmetric reading, in which the two counts are not distinguished at all, the
allowance would be 437/441 and the factor about one and a half; the note's own table commits to the
extensive reading by writing the quantity as N eps with N = 192, so seventy-seven is the figure this
correction adopts.

Nothing else in Review 106 moves: Theorem V0, Theorem V and Lemma V2 are untouched, and no later review
consumes this number - it appears only in Review 106's own note, targets, receipt and atlas entry.

Integer arithmetic only.  No floating point, no division, no rational-number library, no solver.
"""

SIGMA = 2
LEVELS = 3                       # m, the number of levels
CONST = 1                        # c
EPS = (1, 1000)
SLICE = 192                      # M, the plaquettes of the side-four three-dimensional slice
GRID = 1000000
MODEL_BETA = (1, 439)
INSTANCE_BETA = (1, 16)
OLD = (64, 100)                  # the triangle-inequality allowance of Reviews 101 to 104
REPORTED_MODEL = (217841499, 1000000)
REPORTED_INSTANCE = (6975999, 1000000)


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


def rle(a, b):
    return a[0]*b[1] <= b[0]*a[1]


def rlt(a, b):
    return a[0]*b[1] < b[0]*a[1]


def as_reported(pair, grid):
    """pair rounded DOWN onto the reporting grid, so what is shown is a lower bound on the truth."""
    v = pair[0]*grid//pair[1]
    need(v*pair[1] <= pair[0]*grid, "the reported value is not a lower bound")
    return v


# ------------------------------------------------------------------ H1, the program reproduced

def lemma_v1_as_written(bn, bd, sigma, grid):
    """Review 106's own bisection, reproduced byte for byte in behaviour.

    The right-hand side is `inner`, fixed at 1 - c*LEVELS*EPS before the search begins; only the
    left-hand occurrence varies."""
    inner = grid - LEVELS*CONST*grid*EPS[0]//EPS[1]
    need(inner > 0, "the inner allowance is empty")
    lo, hi = 0, raised(10, 6)*grid
    need(sigma*bn*grid*grid < bd*grid*inner, "the level gaps are closed before any distortion")
    while lo < hi:
        mid = (lo + hi + 1)//2
        if sigma*bn*(grid + mid)*grid < bd*grid*inner:
            lo = mid
        else:
            hi = mid - 1
    return lo, grid


def frozen_right_hand_distortion():
    """what c m eps is worth while the search runs, expressed as the matching c M eps.

    c m eps = c*LEVELS*EPS, so the extensive partner it implies is c*SLICE*EPS."""
    return (CONST*SLICE*EPS[0], EPS[1])


# ------------------------------------------------------------------ H2 and H3, solved with one eps

def single_eps_allowance(bn, bd, sigma, m, cap):
    """largest c M eps with sigma beta (1 + c M eps) < 1 - c m eps, BOTH moving together.

    Clearing denominators: c M eps < M (bd - sigma bn) / (sigma bn M + m bd)."""
    num = cap*(bd - sigma*bn)
    den = sigma*bn*cap + m*bd
    need(den > 0, "the denominator vanished")
    need(num > 0, "the level gaps are closed before any distortion")
    return (num, den)


def ceiling(m, cap):
    """the value the allowance rises to as beta falls to zero, and never reaches: M/m."""
    return (cap, m)


def run():
    out = []

    # ---------------------------------------------------------------- H1
    model = lemma_v1_as_written(MODEL_BETA[0], MODEL_BETA[1], SIGMA, GRID)
    inst = lemma_v1_as_written(INSTANCE_BETA[0], INSTANCE_BETA[1], SIGMA, GRID)
    need(model == (REPORTED_MODEL[0], REPORTED_MODEL[1]), "the model figure is not reproduced")
    need(inst == (REPORTED_INSTANCE[0], REPORTED_INSTANCE[1]),
         "the instance figure is not reproduced")
    right = frozen_right_hand_distortion()
    need(rlt(right, REPORTED_MODEL), "the frozen right-hand side is not smaller")
    apart = REPORTED_MODEL[0]*right[1]//(REPORTED_MODEL[1]*right[0])
    locked = SLICE//LEVELS
    need(apart > locked, "the two sides are not further apart than their fixed ratio")
    out.append("R116_H1 statement=THE_TWO_SIDES_OF_LEMMA_V1_WERE_SOLVED_AT_DIFFERENT_VALUES"
               "|left_hand_c_M_eps=BISECTED_AS_A_FREE_VARIABLE"
               "|right_hand_c_m_eps=FROZEN_AT_c_LEVELS_EPS=%d/%d"
               "|reported_left=%d/%d|matching_right=%d/%d|they_differ_by_about=%d_FOLD"
               "|but_they_are_locked_at=M_over_m=%d|reproduced_from_review_106=YES|json=0"
               % (LEVELS*CONST*EPS[0], EPS[1], REPORTED_MODEL[0], REPORTED_MODEL[1],
                  right[0], right[1], apart, locked))

    # ---------------------------------------------------------------- H2
    cap = ceiling(LEVELS, SLICE)
    need(rlt(cap, REPORTED_MODEL), "the reported value does not exceed the ceiling")
    probes = ((1, 439), (1, 16), (1, 100), (1, 1000), (1, 10**6), (1, 10**9))
    for bn, bd in probes:
        a = single_eps_allowance(bn, bd, SIGMA, LEVELS, SLICE)
        need(rlt(a, cap), "an allowance reached or passed the ceiling")
        need(rlt(a, REPORTED_MODEL), "an allowance reached the reported value")
    out.append("R116_H2 statement=THE_REPORTED_VALUE_IS_ABOVE_A_CEILING_THAT_HOLDS_AT_EVERY_COUPLING"
               "|solved_with_one_eps=c_M_eps<M(1-sigma_beta)/(sigma_beta_M+m)"
               "|ceiling=M/m=%d/%d|reported=%d/%d|reported_exceeds_the_ceiling=YES"
               "|so_it_was_unattainable_at_ANY_coupling=YES|couplings_probed=%d|json=0"
               % (cap[0], cap[1], REPORTED_MODEL[0], REPORTED_MODEL[1], len(probes)))

    # ---------------------------------------------------------------- H3
    corrected_model = single_eps_allowance(MODEL_BETA[0], MODEL_BETA[1], SIGMA, LEVELS, SLICE)
    corrected_inst = single_eps_allowance(INSTANCE_BETA[0], INSTANCE_BETA[1], SIGMA, LEVELS, SLICE)
    need(rlt(corrected_model, REPORTED_MODEL), "the corrected model value is not smaller")
    need(rlt(corrected_inst, REPORTED_INSTANCE), "the corrected instance value is not smaller")
    shown_model = as_reported(corrected_model, GRID)
    shown_inst = as_reported(corrected_inst, GRID)
    need((shown_model, shown_inst) == (49326278, 6222222), "a corrected figure moved")
    out.append("R116_H3 statement=THE_DEFENSIBLE_VALUES"
               "|at_the_model_beta_1/439=%d/%d_EXACTLY_%d/%d"
               "|at_the_instance_beta_1/16=%d/%d_EXACTLY_%d/%d"
               "|review_106_reported=%d/%d_AND_%d/%d|json=0"
               % (shown_model, GRID, corrected_model[0], corrected_model[1],
                  shown_inst, GRID, corrected_inst[0], corrected_inst[1],
                  REPORTED_MODEL[0], REPORTED_MODEL[1],
                  REPORTED_INSTANCE[0], REPORTED_INSTANCE[1]))

    # ---------------------------------------------------------------- H4
    gain_reported = REPORTED_MODEL[0]*OLD[1]//(REPORTED_MODEL[1]*OLD[0])
    gain_corrected = corrected_model[0]*OLD[1]//(corrected_model[1]*OLD[0])
    symmetric = (MODEL_BETA[1] - SIGMA*MODEL_BETA[0], MODEL_BETA[1] + SIGMA*MODEL_BETA[0])
    gain_symmetric = symmetric[0]*OLD[1]//(symmetric[1]*OLD[0])
    need(gain_corrected*4 < gain_reported, "the corrected gain is not far below the reported one")
    need(gain_corrected > 1, "the corrected gain is not a gain at all")
    need((gain_reported, gain_corrected, gain_symmetric) == (340, 77, 1), "a gain figure moved")
    out.append("R116_H4 statement=THE_GAIN_IS_REAL_AND_REMAINS_LARGE"
               "|old_allowance=%d/%d|reported_gain=ABOUT_%d_FOLD|corrected_gain=ABOUT_%d_FOLD"
               "|symmetric_reading_allowance=%d/%d|symmetric_reading_gain=ABOUT_%d_FOLD"
               "|the_note_commits_to_the_extensive_reading_by_writing=N_eps_WITH_N=%d"
               "|so_this_correction_adopts=ABOUT_%d_FOLD|json=0"
               % (OLD[0], OLD[1], gain_reported, gain_corrected,
                  symmetric[0], symmetric[1], gain_symmetric, SLICE, gain_corrected))

    out.append("R116_SCOPE_NOTE statement=WHAT_DOES_NOT_MOVE"
               "|theorem_V0=UNTOUCHED|theorem_V=UNTOUCHED|lemma_V2=UNTOUCHED"
               "|no_later_review_consumes_this_number=YES"
               "|it_appears_only_in=REVIEW_106_NOTE_TARGETS_RECEIPT_AND_ATLAS_ENTRY|json=0")
    return out


def control_reported_claimed_attainable():
    a = single_eps_allowance(MODEL_BETA[0], MODEL_BETA[1], SIGMA, LEVELS, SLICE)
    need(rle(REPORTED_MODEL, a), "the reported value is attainable with one eps")


def control_ceiling_claimed_above_the_reported_value():
    need(rlt(REPORTED_MODEL, ceiling(LEVELS, SLICE)), "the ceiling is above the reported value")


def control_corrected_claimed_as_large_as_reported():
    a = single_eps_allowance(MODEL_BETA[0], MODEL_BETA[1], SIGMA, LEVELS, SLICE)
    need(as_reported(a, GRID) == REPORTED_MODEL[0], "the corrected value equals the reported one")


def control_corrected_claimed_no_better_than_the_old():
    a = single_eps_allowance(MODEL_BETA[0], MODEL_BETA[1], SIGMA, LEVELS, SLICE)
    need(rle(a, OLD), "the corrected value is no better than the old allowance")


def control_two_sides_claimed_equal():
    need(frozen_right_hand_distortion()[0]*REPORTED_MODEL[1]
         == REPORTED_MODEL[0]*frozen_right_hand_distortion()[1],
         "the two sides were solved at the same value")


def control_ceiling_claimed_independent_of_the_counts():
    need(ceiling(LEVELS, SLICE) == ceiling(LEVELS + 1, SLICE), "the ceiling ignores the counts")


def control_instance_corrected_claimed_above_reported():
    a = single_eps_allowance(INSTANCE_BETA[0], INSTANCE_BETA[1], SIGMA, LEVELS, SLICE)
    need(rlt(REPORTED_INSTANCE, a), "the corrected instance value is above the reported one")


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
    checks = (control_reported_claimed_attainable, control_ceiling_claimed_above_the_reported_value,
              control_corrected_claimed_as_large_as_reported,
              control_corrected_claimed_no_better_than_the_old, control_two_sides_claimed_equal,
              control_ceiling_claimed_independent_of_the_counts,
              control_instance_corrected_claimed_above_reported, control_broken_power_helper)
    bad = 0
    for c in checks:
        try:
            c()
        except ArithmeticError:
            bad += 1
    need(bad == len(checks), "controls")
    print("R116_CONTROLS|reported_claimed_attainable=REJECTED"
          "|ceiling_claimed_above_the_reported_value=REJECTED"
          "|corrected_claimed_as_large_as_reported=REJECTED"
          "|corrected_claimed_no_better_than_the_old=REJECTED|two_sides_claimed_equal=REJECTED"
          "|ceiling_claimed_independent_of_the_counts=REJECTED"
          "|instance_corrected_claimed_above_reported=REJECTED|broken_power_helper=REJECTED"
          "|rejected=%d/%d|json=0" % (bad, len(checks)))
    print("R116_SCOPE|class=CORRECTION|node=YM4-BUDGET-R116"
          "|corrects=LEMMA_V1_OF_YM4-LEVELS-R106"
          "|defect=THE_TWO_SIDES_WERE_SOLVED_AT_DIFFERENT_VALUES_THOUGH_LOCKED_AT_M_OVER_m"
          "|withdrawn=217841499/1000000_AND_6975999/1000000_AND_THE_FACTOR_OF_ABOUT_340"
          "|corrected=49326278/1000000_AND_6222222/1000000_AND_A_FACTOR_OF_ABOUT_77"
          "|the_gain_is_still_real_and_large=YES"
          "|ceiling_that_holds_at_every_coupling=M/m=64"
          "|theorem_V0_theorem_V_lemma_V2=UNTOUCHED"
          "|no_later_review_consumes_this_number=YES"
          "|found_by=AN_ADVERSARIAL_AGENT_REVIEW_NOT_BY_THE_AUTHOR"
          "|oldest_audit_finding_repaired=YES"
          "|advances_the_open_question=NO|closes_the_open_problem=NO"
          "|second_reviewer=NONE|human_review=NONE|external_review=NONE|status_promotion=NONE"
          "|R94_stays=CONDITIONAL|R89_stays=CONDITIONAL"
          "|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN|json=0")


if __name__ == "__main__":
    main()
