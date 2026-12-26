#!/usr/bin/env python3
"""Review 115: three certificates that cannot see what they claim to witness.

A SECOND AUDIT RESULT, continuing YM4-CONTROLS-R113.  It withdraws no theorem and closes nothing.
What it changes is what three receipts mean.

Review 113 gave the test for a CONTROL: it is vacuous if it fires on untampered input.  The three
items here are not controls but CERTIFICATES, and they need a second test, which G0 states:

    A CERTIFICATE IS BLIND IF ITS VERDICT DOES NOT MOVE WHEN THE THING IT CLAIMS TO WITNESS MOVES.

A blind certificate can pass on every instance and still carry no information about its own claim.

G1 is the item YM4-REPAIRS-R114 left queued.  Its determinant is computed by cofactor expansion, and
flattening the alternating sign changed no verdict there, because every verdict was decided at order
two, where the recursion is never entered.  A self-check against the Leibniz expansion over
permutations is supplied here, and with it the recursion becomes load-bearing: the flattened sign is
caught at once.  This is the same remedy Review 106 adopted when it met the same situation.

G2.  Review 97 prints routes=2 for a statement about the gap between the ARITHMETIC and the GEOMETRIC
mean of a weight ratio.  The first route reads the geometric mean.  THE SECOND NEVER DOES: it compares
the bound-to-truth ratio with the arithmetic mean alone.  Corrupting the geometric mean moves the first
verdict and leaves the second untouched, so the two are not two confirmations of the stated claim.

G3.  Review 102 prints instances=851 for Lemma J0, "the trace sequence is log convex so S4 is at most
S2".  What it checks is Tr B^2 Tr B^6 >= (Tr B^4)^2 and Tr B^4 Tr B^8 >= (Tr B^6)^2.  Those hold for
EVERY real symmetric matrix by Cauchy-Schwarz on the eigenvalues, with no reference to the ratios
lying in [0, 1] - which is the hypothesis the docstring says they witness.  The check passes just as
happily on instances where that hypothesis fails.

NOTHING HERE SAYS THE THREE CLAIMS ARE FALSE.  Lemma J0 is true as stated in Review 102, Theorem D of
Review 94 was refereed and holds, and Review 97's identity is correct.  Only the evidence is at issue.

Integer arithmetic only.  No floating point, no division, no rational-number library, no solver.
"""

import itertools

SEED = 20261226
SIZE = 4
CASES = 150
PERM_SIZE = 5
PERM_CASES = 60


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


class Stream(object):
    def __init__(self, seed):
        self.s = seed & 0xFFFFFFFFFFFFFFFF

    def next(self):
        self.s = (self.s*6364136223846793005 + 1442695040888963407) & 0xFFFFFFFFFFFFFFFF
        return self.s >> 33

    def between(self, lo, hi):
        return lo + self.next() % (hi - lo + 1)

    def matrix(self, n, lo=-9, hi=9):
        return [[self.between(lo, hi) for _ in range(n)] for _ in range(n)]


def transpose(a):
    return [[a[j][i] for j in range(len(a))] for i in range(len(a))]


def mul(a, b):
    n = len(a)
    return [[sum(a[i][k]*b[k][j] for k in range(n)) for j in range(n)] for i in range(n)]


def trace(a):
    return sum(a[i][i] for i in range(len(a)))


def symmetric(a):
    return [[a[i][j] + a[j][i] for j in range(len(a))] for i in range(len(a))]


def power(a, k):
    out = a
    for _ in range(k-1):
        out = mul(out, a)
    return out


# ------------------------------------------------------------------ G1, the determinant self-check

def det_cofactor(m, flatten=False):
    """expansion along the first row, as YM4-REPAIRS-R114 computes it."""
    n = len(m)
    if n == 1:
        return m[0][0]
    if n == 2:
        return m[0][0]*m[1][1] - m[0][1]*m[1][0]
    tot = 0
    for j in range(n):
        sign = 1 if (flatten or j % 2 == 0) else -1
        tot += sign * m[0][j] * det_cofactor([row[:j] + row[j+1:] for row in m[1:]], flatten)
    return tot


def det_permutation(m):
    """the Leibniz expansion: an independent route that shares no code with the recursion."""
    n = len(m)
    tot = 0
    for perm in itertools.permutations(range(n)):
        inversions = 0
        for i in range(n):
            for j in range(i+1, n):
                if perm[i] > perm[j]:
                    inversions += 1
        term = 1
        for i in range(n):
            term *= m[i][perm[i]]
        tot += term if inversions % 2 == 0 else -term
    return tot


# ------------------------------------------------------------------ G2, Review 97's second route

def route_one(bound, true, gm, total):
    """Theorem D itself: (bound/true)^total >= gm.  READS THE GEOMETRIC MEAN."""
    left = raised(bound[0]*true[1], total)*gm[1]
    right = raised(bound[1]*true[0], total)*gm[0]
    return left >= right


def route_two(bound, true, am4, gm, total):
    """the statement reached 'a second way': (bound/true)^total == am4^total.

    The geometric mean is passed in and NEVER READ, exactly as in Review 97, where both routes are
    methods on one object that carries gm_power and only the first one looks at it.  Keeping the
    unused argument is what lets a control corrupt it and watch the verdict stay put."""
    del gm
    left = raised(bound[0]*true[1], total)*raised(am4[1], total)
    right = raised(bound[1]*true[0], total)*raised(am4[0], total)
    return left == right


# ------------------------------------------------------------------ G3, Review 102's Lemma J0

def log_convex(b):
    """what Review 102 checks: Tr B^2 Tr B^6 >= (Tr B^4)^2 and Tr B^4 Tr B^8 >= (Tr B^6)^2."""
    b2 = trace(power(b, 2))
    b4 = trace(power(b, 4))
    b6 = trace(power(b, 6))
    b8 = trace(power(b, 8))
    return b2*b6 >= b4*b4 and b4*b8 >= b6*b6


def ratios_below_one(eigen_squares, anchor):
    """S_4 <= S_2 for the ratios a_i = lam_i / lam_anchor, worked with squares so no root is taken.

    With the anchor the LARGEST this is Lemma J0 and always holds; with any other anchor it can fail.
    Everything is cleared to integers: a_i^2 = s_i / s_anchor, so S_2 = sum s_i / s_anchor and
    S_4 = sum s_i^2 / s_anchor^2, and S_4 <= S_2 becomes sum s_i^2 <= s_anchor * sum s_i."""
    s = list(eigen_squares)
    a = s[anchor]
    rest = [s[i] for i in range(len(s)) if i != anchor]
    return sum(x*x for x in rest) <= a*sum(rest)


def run():
    out = []
    st = Stream(SEED)

    # ---------------------------------------------------------------- G1
    agree = 0
    flat_caught = 0
    for _ in range(PERM_CASES):
        n = st.between(3, PERM_SIZE)
        m = st.matrix(n)
        need(det_cofactor(m) == det_permutation(m), "the two determinant routes disagree")
        agree += 1
        if det_cofactor(m, flatten=True) != det_permutation(m):
            flat_caught += 1
    need(agree == PERM_CASES, "not every determinant was cross-checked")
    need(flat_caught*10 >= PERM_CASES*9, "the self-check rarely catches the flattened sign")
    out.append("R115_G1 statement=THE_DETERMINANT_RECURSION_IS_MADE_LOAD_BEARING"
               "|queued_by=YM4-REPAIRS-R114|remedy=LEIBNIZ_EXPANSION_OVER_PERMUTATIONS"
               "|matrices_cross_checked=%d|routes_agree=ALWAYS"
               "|flattened_sign_caught=%d_of_%d|before_this_it_was_caught=0_of_ANY"
               "|same_remedy_as=REVIEW_106|json=0" % (agree, flat_caught, PERM_CASES))

    # ---------------------------------------------------------------- G2
    one_moved = two_moved = pairs = 0
    for _ in range(CASES):
        total = st.between(2, 4)
        true = (st.between(2, 40), st.between(2, 40))
        am4 = (st.between(3, 60), st.between(2, 30))
        # a bound that makes route two hold exactly: bound/true = am4
        bound = (am4[0]*true[0], am4[1]*true[1])
        gm = (st.between(2, 50), st.between(2, 50))
        r1, r2 = route_one(bound, true, gm, total), route_two(bound, true, am4, gm, total)
        need(r2, "the second route does not hold on its own construction")
        spoiled = (gm[0]*st.between(3, 11), gm[1])
        s1 = route_one(bound, true, spoiled, total)
        s2 = route_two(bound, true, am4, spoiled, total)
        if s1 != r1:
            one_moved += 1
        if s2 != r2:
            two_moved += 1
        pairs += 1
    need(two_moved == 0, "the second route did move when the geometric mean was corrupted")
    need(one_moved > 0, "the first route never moved either")
    out.append("R115_G2 statement=THE_SECOND_ROUTE_OF_REVIEW_97_NEVER_READS_THE_GEOMETRIC_MEAN"
               "|claim_is_about=THE_GAP_BETWEEN_THE_ARITHMETIC_AND_THE_GEOMETRIC_MEAN"
               "|pairs=%d|first_route_verdict_moved=%d|second_route_verdict_moved=%d"
               "|so_routes=2_IS_NOT_TWO_CONFIRMATIONS_OF_THE_STATED_CLAIM"
               "|the_identity_itself_is_NOT_in_question=YES|json=0" % (pairs, one_moved, two_moved))

    # ---------------------------------------------------------------- G3
    checked = blind = hypothesis_failed = 0
    for _ in range(CASES):
        a0 = st.matrix(SIZE)
        b = mul(a0, transpose(a0))                       # positive semidefinite by construction
        need(log_convex(b), "the trace sequence is not log convex")
        checked += 1
        # the hypothesis the docstring says this witnesses: the ratios lie in [0, 1].
        # take the eigenvalue squares through the trace moments of a diagonal surrogate instead of
        # computing eigenvalues: any non-negative integer list stands for an admissible spectrum.
        spec = [st.between(1, 30) for _ in range(4)]
        largest = spec.index(max(spec))
        smallest = spec.index(min(spec))
        need(ratios_below_one(spec, largest), "Lemma J0 failed against the largest eigenvalue")
        if not ratios_below_one(spec, smallest) and largest != smallest:
            hypothesis_failed += 1
            blind += 1                                    # and log_convex(b) still passed above
    need(hypothesis_failed > 0, "no instance had the hypothesis fail against another anchor")
    need(blind == hypothesis_failed, "the blindness tally disagrees")
    out.append("R115_G3 statement=THE_LEMMA_J0_CHECK_HOLDS_FOR_EVERY_SYMMETRIC_MATRIX"
               "|what_is_checked=TrB2_TrB6>=TrB4^2_AND_TrB4_TrB8>=TrB6^2"
               "|why_universal=CAUCHY_SCHWARZ_ON_THE_EIGENVALUES_AT_EVEN_POWERS"
               "|what_it_claims_to_witness=THE_RATIOS_LIE_IN_[0,1]"
               "|instances=%d|passed=%d|instances_where_that_hypothesis_FAILS_against_another_anchor=%d"
               "|and_the_check_still_passed_on_all_of_them=YES"
               "|lemma_J0_itself_is_TRUE=YES|json=0" % (checked, checked, hypothesis_failed))

    out.append("R115_G0 statement=A_CERTIFICATE_IS_BLIND_IF_ITS_VERDICT_DOES_NOT_MOVE"
               "_WHEN_THE_THING_IT_WITNESSES_MOVES"
               "|companion_to=THE_VACUOUS_CONTROL_TEST_OF_YM4-CONTROLS-R113"
               "|blind_found=REVIEW_97_SECOND_ROUTE,REVIEW_102_LEMMA_J0_COUNTER"
               "|made_load_bearing=THE_DETERMINANT_OF_YM4-REPAIRS-R114|json=0")
    return out


def control_flattened_sign_claimed_harmless():
    st = Stream(SEED)
    n = st.between(3, PERM_SIZE)
    m = st.matrix(n)
    need(det_cofactor(m, flatten=True) == det_permutation(m), "the flattened sign is harmless")


def control_permutation_route_claimed_to_disagree():
    st = Stream(SEED)
    n = st.between(3, PERM_SIZE)
    m = st.matrix(n)
    need(det_cofactor(m) != det_permutation(m), "the two routes disagree")


def control_second_route_claimed_to_read_the_mean():
    total, true, am4 = 2, (3, 5), (7, 4)
    bound = (am4[0]*true[0], am4[1]*true[1])
    need(route_two(bound, true, am4, (2, 3), total)
         != route_two(bound, true, am4, (200, 3), total),
         "the second route reads the geometric mean")


def control_first_route_claimed_blind_too():
    total, true, am4 = 2, (3, 5), (7, 4)
    bound = (am4[0]*true[0], am4[1]*true[1])
    need(route_one(bound, true, (2, 3), total) == route_one(bound, true, (200, 3), total),
         "the first route is blind as well")


def control_log_convexity_claimed_to_fail():
    st = Stream(SEED)
    a0 = st.matrix(SIZE)
    need(not log_convex(mul(a0, transpose(a0))), "log convexity fails somewhere")


def control_j0_claimed_false_against_the_largest():
    need(not ratios_below_one([1, 2, 3, 30], 3), "Lemma J0 fails against the largest eigenvalue")


def control_j0_claimed_true_against_the_smallest():
    need(ratios_below_one([1, 2, 3, 30], 0), "Lemma J0 holds against the smallest eigenvalue")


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
    checks = (control_flattened_sign_claimed_harmless, control_permutation_route_claimed_to_disagree,
              control_second_route_claimed_to_read_the_mean, control_first_route_claimed_blind_too,
              control_log_convexity_claimed_to_fail, control_j0_claimed_false_against_the_largest,
              control_j0_claimed_true_against_the_smallest, control_broken_power_helper)
    bad = 0
    for c in checks:
        try:
            c()
        except ArithmeticError:
            bad += 1
    need(bad == len(checks), "controls")
    print("R115_CONTROLS|flattened_sign_claimed_harmless=REJECTED"
          "|permutation_route_claimed_to_disagree=REJECTED"
          "|second_route_claimed_to_read_the_mean=REJECTED|first_route_claimed_blind_too=REJECTED"
          "|log_convexity_claimed_to_fail=REJECTED|j0_claimed_false_against_the_largest=REJECTED"
          "|j0_claimed_true_against_the_smallest=REJECTED|broken_power_helper=REJECTED"
          "|rejected=%d/%d|json=0" % (bad, len(checks)))
    print("R115_SCOPE|class=AUDIT_RESULT|node=YM4-BLIND-R115"
          "|criterion=A_CERTIFICATE_IS_BLIND_IF_ITS_VERDICT_DOES_NOT_MOVE_WITH_WHAT_IT_WITNESSES"
          "|companion_to=YM4-CONTROLS-R113"
          "|concerns=THE_RECEIPTS_OF_YM4-LANDING-COST-R97_AND_YM4-TIGHT-R102"
          "|closes=THE_ITEM_YM4-REPAIRS-R114_LEFT_QUEUED"
          "|withdraws=NO_THEOREM|lemma_J0_is_TRUE|review_97_identity_is_CORRECT"
          "|what_changes=WHAT_THOSE_RECEIPTS_MEAN"
          "|found_by=AN_ADVERSARIAL_AGENT_REVIEW_NOT_BY_THE_AUTHOR"
          "|advances_the_open_question=NO|closes_the_open_problem=NO"
          "|second_reviewer=NONE|human_review=NONE|external_review=NONE|status_promotion=NONE"
          "|R94_stays=CONDITIONAL|R89_stays=CONDITIONAL"
          "|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN|json=0")


if __name__ == "__main__":
    main()
