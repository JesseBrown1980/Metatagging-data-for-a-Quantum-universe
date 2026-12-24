#!/usr/bin/env python3
"""Review 100: what the Review 97 procedure actually returns, and the correction of Review 99.

Review 99 said that a coarse action fitted by score matching leaves an additive constant free on each
torus, and concluded that the box number is not identified at all. The first half is a true statement
about an arbitrary rescaling. The second half does not apply to what was done, and is withdrawn here.

The fitted weight of Review 97 is an explicit local weight,

    M_T(V) = exp( gamma S(V) + sum_i c_i O_i(V) ) ,

with no constant term at all; and a constant added to a LOCAL action is proportional to the volume,
hence to T, and cancels from the box number. So there is nothing free.

  Theorem G.  For every reference R_T and every model M_T, the quantity the procedure returns is

      E(gamma)  +  2 log <exp Delta_2>_2  -  log <exp Delta_4>_4   =   e_M ,     Delta_T = log(M_T / R_T),

  the box number of the model, exactly, and it does not depend on the reference at all.

  Corollary G1.  Review 99's Corollary F2 is withdrawn.  The procedure identifies one number exactly.

  Corollary G2.  The error of the procedure is e(2b) - e_M, the box-number error of the model.  A fit
  error that is exactly proportional to the volume cancels; only the part that is not survives, and the
  part that is not is the finite-size structure of the blocked weight, which the fit never looked at.

  Corollary G3.  The landing reading of Review 97 stays withdrawn, for this reason and not the one given
  in Review 99: nothing in the procedure bounds e(2b) - e_M.

  Corollary G4.  Corollary F1 of Review 99 stands: the loss is unchanged, so every loss recorded in
  Reviews 94 and 97 still stands.

Part 2 measures how large e(2b) - e_M can be.  In the ring the blocked weight is NOT pairwise in general,
so a pairwise model is a genuine truncation.  Fitting it on a local expectation, as the real procedure
does, and then comparing box numbers, shows the size of the error that the procedure cannot see.

Integers only.  A rational is a pair (numerator, denominator) with a positive denominator."""

PAIRS = ((3, 1), (5, 2), (7, 5), (9, 1))          # bond weights (q, p) of the fine ring
KERNELS = ((4, 1), (4, 3), (2, 2))                # blocking kernel (c, a)
REFERENCE = ((2, 1), (3, 1), (5, 2))              # the reference the procedure is run against
MODELS = ((2, 1), (3, 1), (5, 4), (4, 1))         # the fitted model
BLOCKS = (1, 2, 3)
GRID = 240                                        # the model is fitted over t = k / GRID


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


def pairwise(T, Q, P):
    out = {}
    for V in spins(T):
        w = 1
        for j in range(T):
            w *= Q+P*V[j]*V[(j+1) % T]
        out[V] = w
    return out


def walls(V):
    T = len(V)
    return sum(V[j]*V[(j+1) % T] for j in range(T))


# ---- part 1: Theorem G ---------------------------------------------------------------------------------------------

def returns(b, q, p, c, a, Q, P, Qm, Pm):
    """exactly what the Review 97 procedure computes, as a rational:
    exp(E) * <exp D_2>^2 / <exp D_4>, with D_T = log(M_T / R_T), and the box number of the model"""
    w2, den2 = blocked(2, b, q, p, c, a)
    w4, den4 = blocked(4, b, q, p, c, a)
    need(all(v > 0 for v in w2.values()) and all(v > 0 for v in w4.values()), "blocked weight not positive")
    r2, r4 = pairwise(2, Q, P), pairwise(4, Q, P)
    m2, m4 = pairwise(2, Qm, Pm), pairwise(4, Qm, Pm)
    need(all(v > 0 for v in r2.values()) and all(v > 0 for v in r4.values()), "reference not positive")
    need(all(v > 0 for v in m2.values()) and all(v > 0 for v in m4.values()), "model not positive")
    sw2, sw4 = sum(w2.values()), sum(w4.values())
    need(sw2 == ring(2*b, q, p)*den2, "Lemma 1 on the short torus")
    need(sw4 == ring(4*b, q, p)*den4, "Lemma 1 on the tall torus")
    sr2, sr4 = sum(r2.values()), sum(r4.values())
    sm2, sm4 = sum(m2.values()), sum(m4.values())
    expE = cut((raised(sr2, 2), sr4))
    am2 = cut((sm2, sr2))                                   # <exp Delta_2>_2
    am4 = cut((sm4, sr4))                                   # <exp Delta_4>_4
    procedure = cut((expE[0]*raised(am2[0], 2)*am4[1], expE[1]*raised(am2[1], 2)*am4[0]))
    model = cut((raised(sm2, 2), sm4))                      # exp of the box number of the model
    true = cut((raised(sw2, 2), sw4))                       # exp of the box number of the fine ring
    return procedure, model, true


# ---- part 2: how large the truncation error is ------------------------------------------------------------------------

def correlation_of_blocked(T, b, q, p, c, a):
    """<V_j V_(j+1)> in the blocked weight, as a rational"""
    w, _ = blocked(T, b, q, p, c, a)
    top = sum(walls(V)*v for V, v in w.items())
    return cut((top, T*sum(w.values())))


def correlation_of_model(T, Q, P):
    m = pairwise(T, Q, P)
    top = sum(walls(V)*v for V, v in m.items())
    return cut((top, T*sum(m.values())))


def closest_model(T, b, q, p, c, a):
    """the pairwise model whose nearest-neighbour correlation is closest to the blocked weight's,
    over the grid t = k / GRID with 0 <= k <= GRID; comparisons are exact"""
    target = correlation_of_blocked(T, b, q, p, c, a)
    best = None
    for k in range(GRID+1):
        Q, P = GRID, k
        got = correlation_of_model(T, Q, P)
        gap = abs(got[0]*target[1]-target[0]*got[1]), got[1]*target[1]
        if best is None or gap[0]*best[0][1] < best[0][0]*gap[1]:
            best = (gap, (Q, P))
    return best[1], target


# ---- the run -----------------------------------------------------------------------------------------------------------

def main():
    cases = independent = 0
    for b in BLOCKS:
        for q, p in PAIRS:
            for c, a in KERNELS:
                for Qm, Pm in MODELS:
                    first = None
                    for Q, P in REFERENCE:
                        procedure, model, true = returns(b, q, p, c, a, Q, P, Qm, Pm)
                        need(procedure[0]*model[1] == procedure[1]*model[0], "Theorem G fails")
                        cases += 1
                        if first is None:
                            first = procedure
                        else:
                            need(first[0]*procedure[1] == first[1]*procedure[0],
                                 "the procedure moved with the reference")
                            independent += 1
    print("R100_G statement=THE_PROCEDURE_RETURNS_THE_BOX_NUMBER_OF_THE_MODEL_EXACTLY"
          "|evidence=PROVED_AND_CHECKED_IN_MODEL|cases=%d|independent_of_the_reference=%d"
          "|free_constants=NONE|json=0" % (cases, independent))
    print("R100_G1 statement=COROLLARY_F2_OF_REVIEW_99_IS_WITHDRAWN"
          "|reason=A_LOCAL_ACTION_HAS_NO_FREE_CONSTANT_ITS_CONSTANT_IS_PROPORTIONAL_TO_THE_VOLUME|json=0")

    fits = far = 0
    worst = None
    for b in BLOCKS:
        for q, p in PAIRS:
            for c, a in KERNELS:
                (Qm, Pm), target = closest_model(4, b, q, p, c, a)
                _, model, true = returns(b, q, p, c, a, 2, 1, Qm, Pm)
                fits += 1
                # how far the model's box number is from the true one, as an exact rational ratio
                ratio = cut((model[0]*true[1], model[1]*true[0]))
                over = ratio[0]*100 > ratio[1]*101 or ratio[0]*100 < ratio[1]*99
                if over:
                    far += 1
                diff = (abs(model[0]*true[1]-model[1]*true[0]), model[1]*true[1])
                if worst is None or diff[0]*worst[1] > worst[0]*diff[1]:
                    worst = diff
    print("R100_G2 statement=THE_ERROR_IS_THE_BOX_NUMBER_ERROR_OF_THE_MODEL"
          "|fitted_on_a_local_expectation=%d|off_by_more_than_one_per_cent=%d|json=0" % (fits, far))
    print("R100_G3 statement=THE_LANDING_READING_OF_REVIEW_97_STAYS_WITHDRAWN"
          "|reason=NOTHING_BOUNDS_THE_BOX_NUMBER_ERROR_OF_THE_MODEL"
          "|not=THE_REVIEW_99_REASON|json=0")
    print("R100_G4 statement=COROLLARY_F1_OF_REVIEW_99_STANDS"
          "|loss_tables_of_reviews_94_and_97=UNAFFECTED|theorem_E_of_review_97=UNAFFECTED|json=0")


# ---- controls: each must be refused ---------------------------------------------------------------------------------------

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

    # 1. a reference weight that is not positive
    refused(lambda: returns(2, 3, 1, 4, 1, 1, 1, 2, 1), "reference not positive")
    # 2. a model weight that is not positive
    refused(lambda: returns(2, 3, 1, 4, 1, 2, 1, 1, 1), "model not positive")
    # 3. the claim that the procedure returns the true box number rather than the model's
    def wrong_target():
        procedure, model, true = returns(2, 5, 2, 4, 3, 2, 1, 5, 4)
        need(procedure[0]*true[1] == procedure[1]*true[0], "Theorem G fails")
    refused(wrong_target, "procedure against the true value")
    # 4. the claim that the procedure moves with the reference
    def moves():
        one = returns(2, 7, 5, 4, 1, 2, 1, 3, 1)[0]
        two = returns(2, 7, 5, 4, 1, 3, 1, 3, 1)[0]
        need(one[0]*two[1] != one[1]*two[0], "the procedure moved with the reference")
    refused(moves, "procedure claimed to move")
    # 5. the claim that the blocked weight is pairwise, so that no truncation happens
    def pairwise_claim():
        w, _ = blocked(4, 2, 3, 1, 4, 1)
        seen = {}
        for V, v in w.items():
            k = walls(V)
            if k in seen:
                need(seen[k] == v, "the blocked weight is not pairwise")
            seen[k] = v
    refused(pairwise_claim, "blocked weight claimed pairwise")
    # 6. the claim that the fitted model reproduces the local expectation it was fitted on
    def exact_fit():
        (Qm, Pm), target = closest_model(4, 2, 3, 1, 4, 1)
        got = correlation_of_model(4, Qm, Pm)
        need(got[0]*target[1] == got[1]*target[0], "the fitted model reproduces the correlation exactly")
    refused(exact_fit, "fit claimed exact")
    print("R100_CONTROLS rejected=%d/6" % bad)
    print("R100_SCOPE integer_only=YES|division=NONE|model=ISING_RING_NOT_YANG_MILLS"
          "|corrects=REVIEW_99_COROLLARY_F2|restores=THE_PRECISE_STATUS_OF_REVIEW_97")
    print("R100_SCOPE no_status_change=YES|checked_endpoint=17/50_UNCHANGED|continuum_mass_gap=OPEN")


if __name__ == "__main__":
    main()
    controls()
