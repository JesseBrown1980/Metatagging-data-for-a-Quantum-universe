#!/usr/bin/env python3
"""Review 97: what exactly is lost in the landing step of Review 94.

Theorem D of Review 94 bounds the box number of the fine theory by the box number of a coarse reference
plus a remainder.  This program shows, by exact integer arithmetic in a solvable model, that the remainder
is one quantity and nothing else:

    loss  =  log <exp D_4>_4  -  <D_4>_4 ,

the gap between the arithmetic and the geometric mean of the weight ratio W_4 / R_4, taken in the
reference measure on the FOUR-slice torus.  Three further statements are checked:

  * the two-slice torus contributes nothing to the loss: that side of Theorem D is used exactly;
  * adding a constant to D, which is the constant c_T of Review 94, does not move the loss;
  * the loss is one exactly when W_4 / R_4 does not depend on the coarse configuration.

The model is the Ising ring with T*b sites blocked to a ring with T sites, the same model as Review 94.
Nothing here is about Yang-Mills; none of the statements tested uses the group.

Integers only.  A rational is a pair (numerator, denominator) with a positive denominator.  A geometric
mean is an irrational root and is never formed: every comparison raises both sides to the power
sum-of-weights and compares integers."""

PAIRS = ((3, 1), (5, 2), (7, 5), (9, 1))          # bond weights (q, p) of the fine ring
KERNELS = ((1, 0), (4, 1), (4, 3), (2, 2))        # blocking kernel (c, a)
REFERENCE = ((2, 1), (3, 1))                      # bond weights (Q, P) of the coarse reference
BLOCKS = (1, 2, 3)                                # block length b
MARGINS = (((101, 100), "one per cent"), ((11, 10), "one tenth"), ((2, 1), "a factor of two"))


def need(ok, label):
    if not ok:
        raise ArithmeticError(label)


def divisor(a, b):
    while b:
        a, b = b, a % b
    return a if a > 0 else -a


def raised(x, n):
    """integer power by repeated squaring; only multiplication is used, never a power with an exponent"""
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


def add(r, s):
    return cut((r[0]*s[1]+s[0]*r[1], r[1]*s[1]))


def spins(n):
    for m in range(1 << n):
        yield tuple(1-2*(m >> i & 1) for i in range(n))


def ring(n, q, p):
    """sum over the 2^n spin rings of the product of the bond weights q + p s s'"""
    return raised(2*q, n)+raised(2*p, n)


def blocked(T, b, q, p, c, a, skew=0):
    """W_T(V) over the common denominator (2c)^T, for every coarse ring V.
    skew is zero for the kernel of Review 94; any other value leaves the kernel unnormalised."""
    out = {}
    for V in spins(T):
        total = 0
        for s in spins(T*b):
            w = 1
            for i in range(T*b):
                w *= q+p*s[i]*s[(i+1) % (T*b)]
            for j in range(T):
                w *= c+a*V[j]*s[j*b]+skew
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


# ---- the pieces of Theorem D, all exact ------------------------------------------------------------------------------

class Landing(object):
    """every quantity of Theorem D for one model, one blocking and one reference"""

    def __init__(self, b, q, p, c, a, Q, P, tall=4, short=2, flat=False, skew=0):
        w2, den2 = blocked(short, b, q, p, c, a, skew)
        w4, den4 = blocked(tall, b, q, p, c, a, skew)
        r2, r4 = reference(short, Q, P), reference(tall, Q, P)
        need(all(v > 0 for v in w2.values()) and all(v > 0 for v in w4.values()), "blocked weight not positive")
        need(all(v > 0 for v in r2.values()) and all(v > 0 for v in r4.values()), "reference weight not positive")
        sw2, sw4 = sum(w2.values()), sum(w4.values())
        sr2, sr4 = sum(r2.values()), sum(r4.values())
        need(sw2 == ring(short*b, q, p)*den2, "Lemma 1 on the short torus")
        need(sw4 == ring(tall*b, q, p)*den4, "Lemma 1 on the tall torus")
        self.weights = {V: 1 for V in w4} if flat else dict(r4)
        self.total = sum(self.weights.values())

        self.true = cut((raised(sw2, 2), sw4))            # exp of the box number of the fine ring
        self.expE = cut((raised(sr2, 2), sr4))            # exp of the box number of the reference
        self.am2 = cut((sw2, den2*sr2))                   # <exp D_2>_2 , used exactly
        self.am4 = cut((sw4, den4*sr4))                   # <exp D_4>_4 , the arithmetic mean
        mean = (0, 1)
        for V in w4:
            mean = add(mean, (self.weights[V]*w4[V], r4[V]))
        self.am = cut((mean[0], mean[1]*self.total*den4))  # the same mean, weighted by self.weights
        gn, gd = 1, 1
        for V in w4:
            gn *= raised(w4[V], self.weights[V])
            gd *= raised(r4[V]*den4, self.weights[V])
        self.gm_power = cut((gn, gd))                      # the geometric mean raised to the power total
        self.bound_num = self.expE[0]*raised(self.am2[0], 2)
        self.bound_den = self.expE[1]*raised(self.am2[1], 2)

    def exact_identity(self):
        """true == expE * am2 ** 2 / am4 : Lemma 1 written with means, an identity, no inequality"""
        return self.true[0]*self.bound_den*self.am4[0] == self.true[1]*self.bound_num*self.am4[1]

    def am_at_least_gm(self):
        left = raised(self.am[0], self.total)*self.gm_power[1]
        right = raised(self.am[1], self.total)*self.gm_power[0]
        return left >= right, left == right

    def bound_holds(self):
        """Theorem D itself: bound >= true, with the geometric mean kept as a root"""
        left = raised(self.bound_num*self.true[1], self.total)*self.gm_power[1]
        right = raised(self.bound_den*self.true[0], self.total)*self.gm_power[0]
        return left >= right, left == right

    def loss_power(self):
        """(am4 / gm) raised to the power total: the loss of Theorem D, exactly"""
        return cut((raised(self.am4[0], self.total)*self.gm_power[1],
                    raised(self.am4[1], self.total)*self.gm_power[0]))

    def loss_is_the_mean_gap(self):
        """the statement of this note, reached a second way: the ratio bound / true, which is computed
        from both tori, equals am4 / gm, which is computed from the tall torus alone"""
        left = raised(self.bound_num*self.true[1], self.total)*raised(self.am4[1], self.total)
        right = raised(self.bound_den*self.true[0], self.total)*raised(self.am4[0], self.total)
        return left == right

    def loss_above(self, margin):
        """is the loss larger than margin, a rational greater than one"""
        l = self.loss_power()
        return l[0]*raised(margin[1], self.total) > l[1]*raised(margin[0], self.total)


def shift_is_invisible(b, q, p, c, a, Q, P, k):
    """multiplying the reference weight by k on every bond adds a constant to D and changes exp(E) and
    both means, but not their ratio"""
    one, two = Landing(b, q, p, c, a, Q, P), Landing(b, q, p, c, a, k*Q, k*P)
    l1, l2 = one.loss_power(), two.loss_power()
    g = divisor(one.total, two.total)
    e1, e2 = two.total//g, one.total//g
    return raised(l1[0], e1)*raised(l2[1], e2) == raised(l2[0], e2)*raised(l1[1], e1)


def shape_change_moves_the_loss(b, q, p, c, a):
    """two references that are not constant multiples of one another give different losses"""
    one, two = Landing(b, q, p, c, a, 2, 1), Landing(b, q, p, c, a, 3, 1)
    l1, l2 = one.loss_power(), two.loss_power()
    g = divisor(one.total, two.total)
    e1, e2 = two.total//g, one.total//g
    return raised(l1[0], e1)*raised(l2[1], e2) == raised(l2[0], e2)*raised(l1[1], e1)


def constant_ratio_gives_no_loss(b, q, p, Q):
    """with the kernel c = 1, a = 0 and a reference with P = 0 the ratio W_4 / R_4 does not depend on
    the coarse configuration, so the two means agree and the loss is one"""
    l = Landing(b, q, p, 1, 0, Q, 0).loss_power()
    return l[0] == l[1]


# ---- the run ---------------------------------------------------------------------------------------------------------

def main():
    cases = equalities = strict = 0
    over = [0]*len(MARGINS)
    for b in BLOCKS:
        for q, p in PAIRS:
            for c, a in KERNELS:
                for Q, P in REFERENCE:
                    L = Landing(b, q, p, c, a, Q, P)
                    need(L.exact_identity(), "the exact identity fails")
                    ok, eq = L.am_at_least_gm()
                    need(ok, "arithmetic mean below geometric mean")
                    ok2, _ = L.bound_holds()
                    need(ok2, "Theorem D fails")
                    need(L.loss_is_the_mean_gap(), "the loss is not the mean gap")
                    cases += 1
                    if eq:
                        equalities += 1
                    else:
                        strict += 1
                    for i, (m, _) in enumerate(MARGINS):
                        if L.loss_above(m):
                            over[i] += 1
    shifts = 0
    for b in (1, 2):
        for q, p in PAIRS[:2]:
            for c, a in KERNELS[1:3]:
                need(shift_is_invisible(b, q, p, c, a, 2, 1, 2), "the loss moved when D was shifted")
                shifts += 1
    zeros = 0
    for b in BLOCKS:
        for q, p in PAIRS:
            need(constant_ratio_gives_no_loss(b, q, p, 2), "a constant ratio still lost something")
            zeros += 1
    print("R97_IDENTITY statement=BOX_NUMBER_EQUALS_REFERENCE_PLUS_TWO_MEANS|evidence=PROVED_AND_CHECKED_IN_MODEL"
          "|cases=%d|routes=2" % cases)
    print("R97_E_THEOREM statement=THEOREM_D_LOSS_IS_THE_FOUR_SLICE_MEAN_GAP|evidence=PROVED_AND_CHECKED_IN_MODEL"
          "|cases=%d|equalities=%d|strict=%d" % (cases, equalities, strict))
    print("R97_E1 statement=TWO_SLICE_TORUS_USED_EXACTLY|evidence=PROVED|checked_by=THE_SAME_%d_CASES" % cases)
    print("R97_E2 statement=A_CONSTANT_ADDED_TO_DELTA_DOES_NOT_MOVE_THE_LOSS|evidence=PROVED_AND_CHECKED_IN_MODEL"
          "|shifts=%d" % shifts)
    print("R97_E3 statement=NO_LOSS_EXACTLY_WHEN_THE_WEIGHT_RATIO_IS_CONSTANT|evidence=PROVED_AND_CHECKED_IN_MODEL"
          "|zeros=%d" % zeros)
    print("R97_LOSS over_one_per_cent=%d|over_one_tenth=%d|over_a_factor_of_two=%d|model_counts_are_not_evidence"
          "_about_yang_mills=YES" % tuple(over))


# ---- controls: each must be refused ----------------------------------------------------------------------------------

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

    # 1. a kernel that does not sum to one over the coarse variable breaks Lemma 1
    refused(lambda: Landing(2, 3, 1, 4, 1, 2, 1, skew=1), "unnormalised kernel")
    # 2. a reference weight that is not positive: Q = P makes some configurations weigh nothing
    refused(lambda: Landing(2, 3, 1, 4, 1, 1, 1), "reference not positive")
    # 3. the geometric mean taken with equal weights instead of the reference measure
    def flat():
        L = Landing(2, 5, 2, 4, 1, 2, 1, flat=True)
        ok, eq = L.am_at_least_gm()
        need(ok and eq, "the flat mean is not the reference mean")
    refused(flat, "flat weights")
    # 4. the claim that the arithmetic mean never exceeds the geometric mean
    def reversed_mean():
        L = Landing(2, 9, 1, 4, 3, 2, 1)
        ok, eq = L.am_at_least_gm()
        need(not ok or eq, "arithmetic mean is above the geometric mean")
    refused(reversed_mean, "reversed means")
    # 5. the claim that a kernel which does mix the two rings loses nothing
    def false_zero():
        l = Landing(2, 5, 2, 4, 3, 2, 1).loss_power()
        need(l[0] == l[1], "a mixing kernel gave no loss")
    refused(false_zero, "false zero loss")
    # 6. a reference changed in shape, not by a constant, does move the loss
    refused(lambda: need(shape_change_moves_the_loss(1, 5, 2, 4, 1), "the loss moved when D was shifted"),
            "tilted reference")
    print("R97_CONTROLS rejected=%d/6" % bad)
    print("R97_SCOPE integer_only=YES|division=NONE|geometric_mean=NEVER_FORMED|model=ISING_RING_NOT_YANG_MILLS")
    print("R97_SCOPE the_model_tests_the_statements_only=YES|no_status_change=YES|continuum_mass_gap=OPEN")


if __name__ == "__main__":
    main()
    controls()
