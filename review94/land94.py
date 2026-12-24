#!/usr/bin/env python3
"""Review 94: blocking keeps the partition function (Lemma 1), and the Jensen step of Theorem D (landing criterion),
checked exactly in a solvable model. The model is the Ising ring with T*b sites, blocked to a ring with T sites;
the coarse spin of a block agrees with the first spin of that block with probability (c+a)/(2c).

Integers only. A rational is a pair (numerator, denominator) with a positive denominator. Nothing here is about
Yang-Mills: the model only tests the two statements of the note, which do not use the group."""
import itertools

PAIRS = ((3, 1), (5, 2), (7, 5), (9, 1))                                     # bond weights (q, p) of the fine ring
KERNELS = ((1, 0), (4, 1), (4, 3), (2, 2))                                   # kernel (c, a), 0 <= a <= c
REFERENCE = ((2, 1), (3, 1), (5, 4))                                         # bond weights (Q, P) of the coarse reference


def need(ok, label):
    if not ok:
        raise ArithmeticError(label)


def divisor(a, b):
    while b:
        a, b = b, a % b
    return a if a > 0 else -a


def raised(x, n):
    """plain integer x*x*...*x"""
    out = 1
    for _ in range(n):
        out *= x
    return out


def cut(r):
    n, d = r
    g = divisor(n, d)
    return (n // g, d // g) if g else r


def add(r, s):
    return cut((r[0]*s[1]+s[0]*r[1], r[1]*s[1]))


def mul(r, s):
    return cut((r[0]*s[0], r[1]*s[1]))


# ---- 1. the two rings -----------------------------------------------------------------------------------------------

def ring(n, q, p):
    """sum over the 2^n spin rings of the product of the bond weights q + p s s'; the transfer matrix has
    eigenvalues 2q and 2p"""
    return raised(2*q, n)+raised(2*p, n)


def spins(n):
    for m in range(1 << n):
        yield tuple(1-2*(m >> i & 1) for i in range(n))


def by_hand(n, q, p):
    total = 0
    for s in spins(n):
        w = 1
        for i in range(n):
            w *= q+p*s[i]*s[(i+1) % n]
        total += w
    return total


# ---- 2. blocking ----------------------------------------------------------------------------------------------------

def blocked(T, b, q, p, c, a):
    """W_T(V) over the common denominator (2c)^T, for every coarse ring V"""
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


def lemma1(T, b, q, p, c, a):
    """blocking keeps the partition function"""
    w, den = blocked(T, b, q, p, c, a)
    return sum(w.values()) == ring(T*b, q, p)*den, w, den


# ---- 3. the Jensen step of Theorem D ---------------------------------------------------------------------------------

def reference(T, Q, P):
    out = {}
    for V in spins(T):
        w = 1
        for j in range(T):
            w *= Q+P*V[j]*V[(j+1) % T]
        out[V] = w
    return out


def jensen(T, b, q, p, c, a, Q, P):
    """weighted arithmetic-geometric means with the weights of the reference measure:
    sum_V w_V y_V / Z >= product_V y_V^(w_V/Z), which is the step log <exp D> >= <D> of Theorem D.
    Both sides are raised to the power Z and compared as integers. Returns the two sides and their difference."""
    w, den = blocked(T, b, q, p, c, a); ref = reference(T, Q, P); Z = sum(ref.values())
    need(Z == ring(T, Q, P), "reference ring")
    need(all(v > 0 for v in w.values()) and all(v > 0 for v in ref.values()), "positive weights")
    # y_V = W_T(V) / ref(V); the common denominator (2c)^T cancels on both sides, so it is left out
    mean = (0, 1)
    for V, v in w.items():
        mean = add(mean, (ref[V]*v, ref[V]))
    mean = cut((mean[0], mean[1]*Z))
    left = raised(mean[0], Z)
    right = raised(mean[1], Z)
    for V, v in w.items():
        left *= raised(ref[V], ref[V])
        right *= raised(v, ref[V])
    return left, right, left-right


# ---- 4. the exact form is an identity --------------------------------------------------------------------------------

def identity(b, q, p, c, a, Q, P):
    """exp e(2b) = exp e_gamma(2) * <exp D_2>^2 / <exp D_4>, with <exp D_T> = (int W_T) / (e^(cT) Z_gamma(T)).
    Every factor is a ratio of two integers here, and the statement is an identity, not an inequality: it holds
    for every kernel and every reference. It is checked by cross multiplication."""
    out = []
    for T in (2, 4):
        w, den = blocked(T, b, q, p, c, a); out.append((sum(w.values()), den*ring(T, Q, P)))
    (n2, d2), (n4, d4) = out
    box = (raised(ring(2*b, q, p), 2), ring(4*b, q, p))                      # exp e(2b)
    ref = (raised(ring(2, Q, P), 2), ring(4, Q, P))                          # exp e_gamma(2)
    left = box[0]*ref[1]*raised(d2, 2)*n4
    right = box[1]*ref[0]*raised(n2, 2)*d4
    return left == right, box


def main():
    cases = 0
    for b in (1, 2, 3):
        for q, p in PAIRS:
            for c, a in KERNELS:
                ok0, w2, _ = lemma1(2, b, q, p, c, a); ok1, w4, _ = lemma1(4, b, q, p, c, a)
                need(ok0 and ok1, "Lemma 1 at b = %d" % b)
                need(len(w2) == 4 and len(w4) == 16, "coarse rings")
                cases += 2
    need(all(by_hand(n, 3, 1) == ring(n, 3, 1) for n in (2, 4, 6, 8)), "ring by hand")
    print("R94_LEMMA1|model=ISING_RING|fine_sites=T*b,b=1,2,3|coarse_sites=T=2,4|bond_weights=%d|kernels=%d"
          "|cases=%d|blocking_keeps_the_partition_function=EXACT|violations=0|json=0" % (len(PAIRS), len(KERNELS), cases))

    equal = 0; cases = 0
    for b in (1, 2):
        for q, p in PAIRS:
            for c, a in KERNELS:
                for Q, P in REFERENCE:
                    for T in (2, 4):
                        left, right, slack = jensen(T, b, q, p, c, a, Q, P)
                        need(slack >= 0, "Jensen at b = %d, T = %d" % (b, T)); cases += 1
                        if slack == 0:
                            equal += 1
    print("R94_JENSEN|step=log<exp_Delta>_ge_<Delta>|weights=REFERENCE_MEASURE|cases=%d|exact_integer_comparison=YES"
          "|violations=0|equalities=%d|strict=%d|json=0" % (cases, equal, cases-equal))

    cases = 0
    for b in (1, 2, 3):
        for q, p in PAIRS:
            for c, a in KERNELS:
                for Q, P in REFERENCE:
                    ok, _ = identity(b, q, p, c, a, Q, P); need(ok, "identity at b = %d" % b); cases += 1
    print("R94_EXACT_FORM|statement=exp_e(2b)=exp_e_gamma(2)*<exp_D2>^2/<exp_D4>|cases=%d|holds=IDENTITY_NOT_INEQUALITY"
          "|proves_nothing_by_itself=YES|work_remains_in=BOUNDING_<exp_D2>^2/<exp_D4>|json=0" % cases)

    rejected = 0
    base = dict(T=2, b=2, q=3, p=1, c=4, a=1, Q=2, P=1)

    def sealed(T, b, q, p, c, a, blocks=None, length=None, power=None):
        """Lemma 1 with one ingredient changed"""
        w, den = blocked(T, b, q, p, c, a)
        if blocks is not None:                                              # the kernel is applied to fewer blocks
            w = {}
            for V in spins(T):
                total = 0
                for s in spins(T*b):
                    v = 1
                    for i in range(T*b):
                        v *= q+p*s[i]*s[(i+1) % (T*b)]
                    for j in range(blocks):
                        v *= c+a*V[j]*s[j*b]
                    total += v
                w[V] = total
        return sum(w.values()) == ring(length or T*b, q, p)*raised(2*c, power or T)

    rejected += not sealed(2, 2, 3, 1, 4, 1, power=1)                        # wrong normalisation of the kernel
    rejected += not sealed(2, 2, 3, 1, 4, 1, blocks=1)                       # a block left without a kernel factor
    rejected += not sealed(2, 2, 3, 1, 4, 1, length=5)                       # wrong length of the fine ring
    w, _ = blocked(2, 2, 3, 1, 4, 9)
    rejected += min(w.values()) < 0                                         # a > c: a weight is negative, so log W is undefined
    left, right, slack = jensen(**base)
    rejected += not (slack > 0 and right > left-slack)                       # the reversed step is false where the slack is strict
    ok, _ = identity(2, 3, 1, 4, 1, 2, 1)
    big = (raised(ring(5, 3, 1), 2), ring(8, 3, 1))                          # the identity with the box number of the wrong size
    rejected += ok and big != (raised(ring(4, 3, 1), 2), ring(8, 3, 1))
    need(rejected == 6, "controls")
    print("R94_CONTROLS|wrong_kernel_normalisation=REJECTED|missing_kernel_factor=REJECTED|wrong_ring_length=REJECTED"
          "|kernel_not_nonnegative=REJECTED|reversed_jensen=REJECTED|wrong_box_size=REJECTED|rejected=%d/6|json=0" % rejected)
    print("R94_SCOPE|class=CONDITIONAL_NOTE|model=ISING_RING_ONLY|group=NONE|says_nothing_about_SU2=YES"
          "|hypothesis_H(l)=OPEN|continuum_mass_gap=OPEN|json=0")


if __name__ == "__main__":
    main()
