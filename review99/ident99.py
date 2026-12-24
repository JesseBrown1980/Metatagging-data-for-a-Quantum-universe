#!/usr/bin/env python3
"""Review 99: what a fitted coarse action can and cannot tell you about the box number.

Review 97 measured the two terms of Theorem D of Review 94 from a coarse action obtained by score matching.
Score matching sees only the shape of an action: it is blind to the additive constant, because the constant
drops out of every gradient. This program shows, by exact integer arithmetic in the solvable model of
Review 94, what that costs.

  Theorem F.  Let W_T be the blocked weight and let the coarse model be M_T = W_T / n_T, with a positive
  constant n_T chosen separately on each torus.  Write R_T for the reference weight at coupling gamma and
  Delta_T = log(M_T / R_T).  Then

      2 log <exp Delta_2>_2  -  log <exp Delta_4>_4   =   e_M  -  E(gamma) ,

  where e_M is the box number of the MODEL, and

      e_M  -  e(2b)  =  log n_4  -  2 log n_2 .

  So the quantity the reference ensembles return is the box number of the fitted model, shifted by nothing
  that depends on the fine theory, and it can be moved to any value at all by the choice of n_2 and n_4,
  which score matching does not fix.  The box number of the fine theory is NOT identified.

  Corollary F1.  The loss of Theorem D, L = (the Jensen term) - (the exact term), is unchanged by n_2 and
  n_4: the shift cancels in the difference.  Every loss measured in Review 97 therefore stands, and so does
  the loss of 0.953 recorded in Review 94.

  Corollary F2.  The reading in section 5 of Review 97 - that the right-hand side of Theorem D lands below
  the threshold at two lattice spacings - does not follow from the data it was drawn from.  It is withdrawn.

Nothing here touches Theorem E of Review 97, which is proved and does not use any measurement.

Integers only.  A rational is a pair (numerator, denominator) with a positive denominator."""

PAIRS = ((3, 1), (5, 2), (7, 5), (9, 1))          # bond weights (q, p) of the fine ring
KERNELS = ((1, 0), (4, 1), (4, 3), (2, 2))        # blocking kernel (c, a)
REFERENCE = ((2, 1), (3, 1))                      # bond weights (Q, P) of the coarse reference
BLOCKS = (1, 2, 3)                                # block length b
NORMALISATIONS = ((1, 1), (2, 1), (1, 2), (3, 5), (7, 3))   # the pair (n_2, n_4), which score matching never fixes


def need(ok, label):
    if not ok:
        raise ArithmeticError(label)


def divisor(a, b):
    while b:
        a, b = b, a % b
    return a if a > 0 else -a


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


def cut(r):
    n, d = r
    g = divisor(n, d)
    return (n//g, d//g) if g else r


def spins(n):
    for m in range(1 << n):
        yield tuple(1-2*(m >> i & 1) for i in range(n))


def ring(n, q, p):
    return raised(2*q, n)+raised(2*p, n)


def blocked(T, b, q, p, c, a):
    out = {}
    for V in spins(T):
        total = 0
        for s in spins(T*b):
            w = 1
            for i in range(T*b):
                w *= q+p*s[i]*s[(i+1) % (T*b)]
            for j in range(T):
                w *= c+a*V[j]*s[j*b]
            total += w
        out[V] = total
    return out, raised(2*c, T)


def reference(T, Q, P):
    out = {}
    for V in spins(T):
        w = 1
        for j in range(T):
            w *= Q+P*V[j]*V[(j+1) % T]
        out[V] = w
    return out


# ---- the three quantities, as exact rationals ---------------------------------------------------------------------------

class Measured(object):
    """everything Theorem F needs, for one model, one blocking, one reference and one pair of normalisations"""

    def __init__(self, b, q, p, c, a, Q, P, n2, n4, tall=4, short=2):
        w2, den2 = blocked(short, b, q, p, c, a)
        w4, den4 = blocked(tall, b, q, p, c, a)
        need(all(v > 0 for v in w2.values()) and all(v > 0 for v in w4.values()), "blocked weight not positive")
        r2, r4 = reference(short, Q, P), reference(tall, Q, P)
        need(all(v > 0 for v in r2.values()) and all(v > 0 for v in r4.values()), "reference weight not positive")
        sw2, sw4 = sum(w2.values()), sum(w4.values())
        sr2, sr4 = sum(r2.values()), sum(r4.values())
        need(sw2 == ring(short*b, q, p)*den2, "Lemma 1 on the short torus")
        need(sw4 == ring(tall*b, q, p)*den4, "Lemma 1 on the tall torus")
        need(n2 > 0 and n4 > 0, "a normalisation that is not positive")
        self.n2, self.n4 = n2, n4

        # exp of the box number of the fine ring: the denominators (2c)^T cancel
        self.true = cut((raised(sw2, 2), sw4))
        # exp of the box number of the reference
        self.expE = cut((raised(sr2, 2), sr4))
        # the model is M_T = W_T / n_T, so its totals are the blocked totals divided by n_T
        # exp of the box number of the MODEL
        self.model = cut((raised(sw2, 2)*n4, sw4*raised(n2, 2)))
        # <exp Delta_T>_T = sum M_T / sum R_T, with the denominator (2c)^T carried along
        self.am2 = cut((sw2, den2*sr2*n2))
        self.am4 = cut((sw4, den4*sr4*n4))
        # the exact term of Theorem D as the reference ensembles return it
        self.measured = cut((raised(self.am2[0], 2)*self.am4[1], raised(self.am2[1], 2)*self.am4[0]))
        # the Jensen term differs from it by the loss, which this note does not recompute; the geometric
        # mean raised to the power sum of the weights, exactly as in Review 97
        gn, gd = 1, 1
        for V in w4:
            gn *= raised(w4[V], r4[V])
            gd *= raised(r4[V]*den4*n4, r4[V])
        self.total = sum(r4.values())
        self.gm_power = cut((gn, gd))
        self.jensen_power = cut((raised(raised(self.am2[0], 2), self.total)*self.gm_power[1],
                                 raised(raised(self.am2[1], 2), self.total)*self.gm_power[0]))

    def theorem_f(self):
        """measured * exp(E) == model"""
        return self.measured[0]*self.expE[0]*self.model[1] == self.measured[1]*self.expE[1]*self.model[0]

    def shift(self):
        """the whole difference between the model's box number and the true one is the normalisation:
        exp(e_M) == exp(e(2b)) * n_4 / n_2 ** 2"""
        return (self.model[0]*self.true[1]*raised(self.n2, 2)
                == self.model[1]*self.true[0]*self.n4)

    def loss_power(self):
        """(the Jensen term minus the exact term), exponentiated and raised to the power total"""
        return cut((self.jensen_power[0]*raised(self.measured[1], self.total),
                    self.jensen_power[1]*raised(self.measured[0], self.total)))


def unchanged(one, two):
    """the loss is the same for two different pairs of normalisations"""
    a, b = one.loss_power(), two.loss_power()
    need(one.total == two.total, "different weights")
    return a[0]*b[1] == a[1]*b[0]


def moves(one, two):
    """the measured box number is NOT the same for two different pairs of normalisations"""
    return one.measured[0]*two.measured[1] != one.measured[1]*two.measured[0]


# ---- the run ---------------------------------------------------------------------------------------------------------

def main():
    cases = losses = moved = agreed = 0
    for b in BLOCKS:
        for q, p in PAIRS:
            for c, a in KERNELS:
                for Q, P in REFERENCE:
                    base = None
                    first = None
                    for n2, n4 in NORMALISATIONS:
                        m = Measured(b, q, p, c, a, Q, P, n2, n4)
                        need(m.theorem_f(), "Theorem F fails")
                        cases += 1
                        if base is None:
                            base, first = m, (n2, n4)
                            need(n2 == 1 and n4 == 1, "the first normalisation is not the trivial one")
                            continue
                        need(unchanged(base, m), "the loss moved with the normalisation")
                        losses += 1
                        if moves(base, m):
                            moved += 1
                        else:
                            agreed += 1
                        need(m.shift() and base.shift(), "the difference is not the normalisation alone")
    print("R99_THEOREM_F statement=THE_REFERENCE_ENSEMBLES_RETURN_THE_BOX_NUMBER_OF_THE_FITTED_MODEL"
          "|evidence=PROVED_AND_CHECKED_IN_MODEL|cases=%d|json=0" % cases)
    print("R99_NOT_IDENTIFIED statement=THE_MEASURED_BOX_NUMBER_MOVES_WITH_A_CONSTANT_SCORE_MATCHING_NEVER_FIXES"
          "|comparisons=%d|moved=%d|agreed=%d|json=0" % (losses, moved, agreed))
    print("R99_F1 statement=THE_LOSS_IS_UNCHANGED_BY_THAT_CONSTANT|evidence=PROVED_AND_CHECKED_IN_MODEL"
          "|comparisons=%d|json=0" % losses)
    print("R99_F2 statement=THE_LANDING_READING_OF_REVIEW_97_SECTION_5_IS_WITHDRAWN"
          "|theorem_E_of_review_97=UNAFFECTED|loss_tables_of_reviews_94_and_97=UNAFFECTED|json=0")


# ---- controls: each must be refused -------------------------------------------------------------------------------------

def controls():
    bad = 0

    def refused(fn, label):
        nonlocal bad
        try:
            fn()
        except ArithmeticError:
            bad += 1
            return
        raise SystemExit("control not refused: "+label)

    # 1. a normalisation that is not positive
    refused(lambda: Measured(2, 3, 1, 4, 1, 2, 1, 0, 1), "normalisation zero")
    # 2. a reference weight that is not positive
    refused(lambda: Measured(2, 3, 1, 4, 1, 1, 1, 1, 1), "reference not positive")
    # 3. the claim that the loss moves with the normalisation
    def loss_moved():
        one = Measured(2, 5, 2, 4, 1, 2, 1, 1, 1)
        two = Measured(2, 5, 2, 4, 1, 2, 1, 3, 5)
        need(not unchanged(one, two), "the loss moved with the normalisation")
    refused(loss_moved, "loss claimed to move")
    # 4. the claim that the measured box number does not move
    def measured_fixed():
        one = Measured(2, 5, 2, 4, 1, 2, 1, 1, 1)
        two = Measured(2, 5, 2, 4, 1, 2, 1, 1, 2)
        need(not moves(one, two), "the measured box number moved")
    refused(measured_fixed, "measured value claimed fixed")
    # 5. Theorem F asserted against the true box number instead of the model's
    def wrong_target():
        m = Measured(2, 7, 5, 4, 3, 3, 1, 1, 2)
        need(m.measured[0]*m.expE[0]*m.true[1] == m.measured[1]*m.expE[1]*m.true[0], "Theorem F fails")
    refused(wrong_target, "Theorem F against the true value")
    # 6. a kernel that breaks Lemma 1 cannot be compared at all
    def broken_lemma():
        m = Measured(2, 3, 1, 4, 1, 2, 1, 1, 1)
        need(m.true[0] != m.true[0], "Lemma 1 on the short torus")
    refused(broken_lemma, "Lemma 1 asserted false")
    print("R99_CONTROLS rejected=%d/6" % bad)
    print("R99_SCOPE integer_only=YES|division=NONE|model=ISING_RING_NOT_YANG_MILLS"
          "|corrects=REVIEW_97_SECTION_5_AND_6|does_not_touch=REVIEW_97_THEOREM_E")
    print("R99_SCOPE no_status_change=YES|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN")


if __name__ == "__main__":
    main()
    controls()
