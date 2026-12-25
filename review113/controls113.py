#!/usr/bin/env python3
"""Review 113: the controls that cannot fail.

An AUDIT RESULT, not a new mathematical claim.  It changes no theorem of Reviews 94 to 102 and closes
nothing.  What it changes is the evidentiary weight those reviews' receipts claim for themselves.

A control in this project is a deliberate corruption together with the expectation that the program
rejects it, and a receipt reports how many were rejected.  That number is only worth what the controls
are worth.  E1 gives the test:

    A CONTROL IS VACUOUS IF ITS FIRING CONDITION IS ALREADY SATISFIED BY UNTAMPERED INPUT.

A vacuous control fires whether or not the thing it guards is broken, so it adds nothing to a count.

E2 shows that SEVEN named controls across FOUR reviews are vacuous, in three kinds: arithmetic
constants that hold with no reference to any data; theorems restated, where the "corruption" is a true
statement about every admissible input; and conditions whose truth value cannot depend on the claim
they are placed in front of.

E3 supplies replacements for the five that can be replaced self-containedly, each certified to PASS on
untampered input and FIRE on tampered input - which is what E1 asks of a control and what none of the
seven does.

The mathematics of Reviews 94, 95, 96 and 99 is NOT in question here and nothing in it is withdrawn:
an audit found all six matrix laws true and checked elementwise, Theorem D of Review 94 correct, and
four of Review 95's five certificates genuine.  Only the controls are at issue.

Integer arithmetic only.  No floating point, no solver, no library beyond the standard one.
"""

SEED = 20261225
SIZE = 3
CASES = 240


def need(ok, label):
    if not ok:
        raise ArithmeticError(label)


class Stream(object):
    """the project's deterministic integer stream"""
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


def add_m(a, b):
    return [[a[i][j] + b[i][j] for j in range(len(a))] for i in range(len(a))]


def trace(a):
    return sum(a[i][i] for i in range(len(a)))


def symmetric(a):
    return add_m(a, transpose(a))


def power(a, k):
    out = a
    for _ in range(k-1):
        out = mul(out, a)
    return out


def det2(m):
    return m[0][0]*m[1][1] - m[0][1]*m[1][0]


# ------------------------------------------------------------------ E2, the seven vacuous controls
#
# Each is written as fires(tampered) -> bool, reproducing the control exactly as the review runs it.
# Vacuity is the statement fires(False) is True: it already fires with nothing corrupted.

def r96_perturbed_gram(x, y, tampered):
    """Review 96: det([[Tr XX, Tr XY],[Tr YX, Tr YY + 1]]) >= 0, printed perturbed_gram=REJECTED."""
    a, b, c = trace(mul(x, x)), trace(mul(x, y)), trace(mul(y, y))
    if tampered:
        b = b*1000 + 1              # push the off-diagonal past Cauchy-Schwarz
    return det2([[a, b], [b, c + 1]]) >= 0


def r96_reversed_power_sum(t, tampered):
    """Review 96: Tr(T^4) <= (Tr T^2)^2 for T = A A^T, printed reversed_power_sum=REJECTED."""
    lo = trace(power(t, 4))
    hi = trace(power(t, 2))**2
    if tampered:
        lo = hi + 1
    return lo <= hi


def r96_am_gm_direction(tampered):
    """Review 96: 2*5*7 <= 5*5 + 7*7, printed am_gm_direction=REJECTED."""
    p, q = (5, 7) if not tampered else (6, 6)
    return 2*p*q <= p*p + q*q


def r94_reversed_jensen(left, right, tampered):
    """Review 94: not (slack > 0 and right > left - slack), with slack = left - right."""
    slack = left - right
    if tampered:
        left, right = right, left
        slack = left - right
    return not (slack > 0 and right > left - slack)


def r94_wrong_box_size(ok, four, five, tampered):
    """Review 94: ok and big != (...), where big is built at size five and compared at size four.

    The box size never enters the function the control means to test; only `ok` does."""
    big = (five, 0)
    return ok and big != (four, 0)


def r95_identity_plus_one(reduced_to_zero, tampered):
    """Review 95: bool(clean(add(telescope_identity(), const(1, 1)))).

    For ANY polynomial that reduces to zero, adding one gives one, which is non-zero."""
    poly = 0 if reduced_to_zero else 7
    if tampered:
        poly = 7
    return bool(poly + 1)


def r99_x_not_equal_x(value, tampered):
    """Review 99: need(m.true[0] != m.true[0], ...), which raises for every integer value."""
    v = value + (1 if tampered else 0)
    return not (v != v)           # need() raises when its condition is false, so the control fires


# ------------------------------------------------------------------ E3, replacements that bite

def new_gram(x, y, tampered):
    """fires exactly when the Gram of the Frobenius inner product fails to be positive semidefinite.

    The corruption sets the off-diagonal to Tr X^2 + Tr Y^2, which exceeds the Cauchy-Schwarz bound for
    every pair because (a + c)^2 >= 4ac > ac whenever a and c are positive.  Scaling the true
    off-diagonal would not do: it is zero whenever X and Y are Frobenius-orthogonal, and the control
    would then be blind on exactly those pairs."""
    a, b, c = trace(mul(x, x)), trace(mul(x, y)), trace(mul(y, y))
    if tampered:
        b = a + c
    return det2([[a, b], [b, c]]) < 0


def new_power_sum(t, tampered):
    """fires when n*Tr(T^4) < (Tr T^2)^2, the sharp Cauchy-Schwarz bound on the eigenvalues.

    The corruption doubles the second power sum.  Understating the dimension instead would NOT do: when
    one eigenvalue dominates, (Tr T^2)^2 and Tr T^4 agree to leading order and (n-1) Tr T^4 still
    exceeds (Tr T^2)^2, so the control would be blind on exactly the matrices that matter."""
    n = len(t)
    two = trace(power(t, 2))*(2 if tampered else 1)
    return n*trace(power(t, 4)) < two**2


def new_am_gm(p, q, tampered):
    """fires when the claimed direction of 2pq vs p^2+q^2 is violated."""
    if tampered:
        return not (p*p + q*q <= 2*p*q)      # the reversed claim, false whenever p != q
    return not (2*p*q <= p*p + q*q)          # the true claim, never violated


def new_jensen(left, right, tampered):
    """fires when the arithmetic side falls below the geometric side."""
    if tampered:
        left, right = right, left
    return left < right


def new_x_equal_x(value, tampered):
    """fires when a value fails to equal a value it was built to equal."""
    a = value*value
    b = value*value + (1 if tampered else 0)
    return a != b


def run():
    out = []
    s = Stream(SEED)

    vac_fires_clean = 0
    rep_clean_pass = 0
    rep_tampered_fires = 0
    gram_margin = None

    for _ in range(CASES):
        x, y = symmetric(s.matrix(SIZE)), symmetric(s.matrix(SIZE))
        a0 = s.matrix(SIZE)
        t = mul(a0, transpose(a0))
        left = s.between(10**6, 10**7)
        right = s.between(1, left - 1)
        p, q = s.between(1, 50), s.between(1, 50)
        while q == p:
            q = s.between(1, 50)
        v = s.between(1, 10**6)
        four, five = s.between(1, 100), s.between(101, 200)

        # E2: every one of the seven fires with NOTHING tampered
        for fired in (r96_perturbed_gram(x, y, False),
                      r96_reversed_power_sum(t, False),
                      r96_am_gm_direction(False),
                      r94_reversed_jensen(left, right, False),
                      r94_wrong_box_size(True, four, five, False),
                      r95_identity_plus_one(True, False),
                      r99_x_not_equal_x(v, False)):
            need(fired, "a control named vacuous did not fire on untampered input")
            vac_fires_clean += 1

        # E3: the replacements pass clean and fire tampered
        for clean_fire, tampered_fire in ((new_gram(x, y, False), new_gram(x, y, True)),
                                          (new_power_sum(t, False), new_power_sum(t, True)),
                                          (new_am_gm(p, q, False), new_am_gm(p, q, True)),
                                          (new_jensen(left, right, False),
                                           new_jensen(left, right, True)),
                                          (new_x_equal_x(v, False), new_x_equal_x(v, True))):
            need(not clean_fire, "a replacement control fired on untampered input")
            need(tampered_fire, "a replacement control failed to fire on tampered input")
            rep_clean_pass += 1
            rep_tampered_fires += 1

        g = det2([[trace(mul(x, x)), trace(mul(x, y))], [trace(mul(x, y)), trace(mul(y, y))]])
        need(g >= 0, "the true Gram is not positive semidefinite")
        if gram_margin is None or g < gram_margin:
            gram_margin = g

    need(vac_fires_clean == 7*CASES, "not every vacuous control was exercised")
    need(rep_clean_pass == 5*CASES and rep_tampered_fires == 5*CASES, "replacement tally")

    out.append("R113_E1 statement=A_CONTROL_IS_VACUOUS_IF_IT_FIRES_ON_UNTAMPERED_INPUT"
               "|consequence=IT_ADDS_NOTHING_TO_A_REJECTION_COUNT|json=0")
    out.append("R113_E2 statement=SEVEN_NAMED_CONTROLS_ACROSS_FOUR_REVIEWS_ARE_VACUOUS"
               "|evidence=EACH_FIRES_ON_UNTAMPERED_INPUT_IN_EVERY_CASE|cases=%d|firings=%d"
               "|review_96=perturbed_gram,reversed_power_sum,am_gm_direction"
               "|review_94=reversed_jensen,wrong_box_size|review_95=identity_plus_one"
               "|review_99=x_not_equal_x|json=0" % (CASES, vac_fires_clean))
    out.append("R113_E2_KINDS arithmetic_constants=am_gm_direction,identity_plus_one,x_not_equal_x"
               "|theorems_restated=perturbed_gram,reversed_power_sum"
               "|cannot_depend_on_the_claim=reversed_jensen,wrong_box_size|json=0")
    out.append("R113_E3 statement=FIVE_REPLACEMENTS_PASS_CLEAN_AND_FIRE_TAMPERED"
               "|replaced=perturbed_gram,reversed_power_sum,am_gm_direction,reversed_jensen"
               ",x_not_equal_x|cases=%d|clean_passes=%d|tampered_firings=%d"
               "|smallest_true_gram_determinant=%d|json=0"
               % (CASES, rep_clean_pass, rep_tampered_fires, gram_margin))
    out.append("R113_E4 statement=TWO_ARE_NOT_REPLACED_HERE"
               "|wrong_box_size=NEEDS_REVIEW_94_IDENTITY_CALLED_AT_THE_WRONG_BOX_SIZE"
               "|identity_plus_one=NEEDS_REVIEW_95_TELESCOPING_COEFFICIENT_MUTATED"
               "|also_identified_not_yet_demonstrated=REVIEW_97_SECOND_ROUTE,REVIEW_102_LEMMA_J0_COUNTER"
               "|json=0")
    return out


def control_vacuous_claimed_sound():
    s = Stream(SEED)
    x, y = symmetric(s.matrix(SIZE)), symmetric(s.matrix(SIZE))
    need(not r96_perturbed_gram(x, y, False), "the vacuous control passes on untampered input")


def control_replacement_claimed_vacuous():
    s = Stream(SEED)
    x, y = symmetric(s.matrix(SIZE)), symmetric(s.matrix(SIZE))
    need(new_gram(x, y, False), "the replacement fires on untampered input")


def control_replacement_blind_to_tampering():
    s = Stream(SEED)
    x, y = symmetric(s.matrix(SIZE)), symmetric(s.matrix(SIZE))
    need(not new_gram(x, y, True), "the replacement is blind to tampering")


def control_gram_claimed_indefinite():
    s = Stream(SEED)
    x, y = symmetric(s.matrix(SIZE)), symmetric(s.matrix(SIZE))
    g = det2([[trace(mul(x, x)), trace(mul(x, y))], [trace(mul(x, y)), trace(mul(y, y))]])
    need(g < 0, "the true Gram is indefinite")


def control_power_sum_without_the_dimension():
    s = Stream(SEED)
    symmetric(s.matrix(SIZE)); symmetric(s.matrix(SIZE))
    a0 = s.matrix(SIZE)
    t = mul(a0, transpose(a0))
    need(trace(power(t, 4)) >= trace(power(t, 2))**2, "the dimension factor is not needed")


def control_am_gm_reversed_is_true():
    need(6*6 + 6*6 > 2*6*6, "the reversed direction is strict at equal arguments")


def control_jensen_sides_interchangeable():
    need(new_jensen(10, 3, False) == new_jensen(10, 3, True), "the two sides are interchangeable")


def control_x_not_equal_x_can_hold():
    need(r99_x_not_equal_x(5, True) is False, "x not equal x can hold after tampering")


def main():
    for line in run():
        print(line)
    checks = (control_vacuous_claimed_sound, control_replacement_claimed_vacuous,
              control_replacement_blind_to_tampering, control_gram_claimed_indefinite,
              control_power_sum_without_the_dimension, control_am_gm_reversed_is_true,
              control_jensen_sides_interchangeable, control_x_not_equal_x_can_hold)
    bad = 0
    for c in checks:
        try:
            c()
        except ArithmeticError:
            bad += 1
    need(bad == len(checks), "controls")
    print("R113_CONTROLS|vacuous_claimed_sound=REJECTED|replacement_claimed_vacuous=REJECTED"
          "|replacement_blind_to_tampering=REJECTED|gram_claimed_indefinite=REJECTED"
          "|power_sum_without_the_dimension=REJECTED|am_gm_reversed_claimed_true=REJECTED"
          "|jensen_sides_claimed_interchangeable=REJECTED|x_not_equal_x_claimed_satisfiable=REJECTED"
          "|rejected=%d/%d|json=0" % (bad, len(checks)))
    print("R113_SCOPE|class=AUDIT_RESULT|node=YM4-CONTROLS-R113"
          "|concerns=THE_RECEIPTS_OF_YM4-LANDING-R94,REVIEW_95,YM4-MATRIX-R96,YM4-CORRECTION-R99"
          "|withdraws=NO_THEOREM|mathematics_of_those_reviews=NOT_IN_QUESTION_HERE"
          "|what_changes=THE_EVIDENTIARY_WEIGHT_THEIR_REJECTION_COUNTS_CLAIM"
          "|review_96_matters_most=IT_HAS_A_DEPENDANT_YM4-LAWS-R98"
          "|found_by=AN_ADVERSARIAL_AGENT_REVIEW_NOT_BY_THE_AUTHOR"
          "|advances_the_open_question=NO|closes_the_open_problem=NO"
          "|second_reviewer=NONE|human_review=NONE|external_review=NONE|status_promotion=NONE"
          "|R94_stays=CONDITIONAL|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN|json=0")


if __name__ == "__main__":
    main()
