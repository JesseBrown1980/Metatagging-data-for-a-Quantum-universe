#!/usr/bin/env python3
"""Review 95: certificates for the inequalities that Reviews 82, 89 and 93 rest on.

Each one is reduced to a statement that integer arithmetic settles:
  - a polynomial identity with integer coefficients, checked by expanding both sides;
  - or a polynomial that is nonnegative on a box, certified by its Bernstein coefficients:
    p(x) = sum over k of c_k * prod_i C(d_i, k_i) ... written here as p(x) = sum c_k prod x_i^(k_i) (1-x_i)^(d_i-k_i),
    where every basis function is nonnegative on [0,1]^n, so c_k >= 0 for all k implies p >= 0 there;
  - or a polynomial with no negative coefficient, which is nonnegative where its variables are.
No solver is used and no floating point: a polynomial is a dictionary from exponent tuples to integers."""
import itertools


def need(ok, label):
    if not ok:
        raise ArithmeticError(label)


def clean(p):
    return {e: c for e, c in p.items() if c}


def const(c, n):
    return clean({(0,)*n: c})


def var(i, n):
    return {tuple(1 if j == i else 0 for j in range(n)): 1}


def add(*ps):
    out = {}
    for p in ps:
        for e, c in p.items():
            out[e] = out.get(e, 0)+c
    return clean(out)


def neg(p):
    return {e: -c for e, c in p.items()}


def mul(*ps):
    out = ps[0]
    for p in ps[1:]:
        new = {}
        for e, c in out.items():
            for f, d in p.items():
                g = tuple(x+y for x, y in zip(e, f)); new[g] = new.get(g, 0)+c*d
        out = clean(new)
    return out


def scale(p, k):
    return clean({e: c*k for e, c in p.items()})


def power(p, k, n):
    out = const(1, n)
    for _ in range(k):
        out = mul(out, p)
    return out


def degrees(p, n):
    return [max((e[i] for e in p), default=0) for i in range(n)]


def binomial(n, k):
    if k < 0 or k > n:
        return 0
    out = 1
    for i in range(k):
        out = out*(n-i)//(i+1)
    return out


def bernstein(p, n, deg=None):
    """coefficients of p in the basis x^k (1-x)^(d-k) on the box [0,1]^n, as integers"""
    d = deg or degrees(p, n)
    out = {}
    for e, c in p.items():
        for k in itertools.product(*[range(e[i], d[i]+1) for i in range(n)]):
            w = c
            for i in range(n):
                w *= binomial(d[i]-e[i], k[i]-e[i])
            out[k] = out.get(k, 0)+w
    return clean(out), d


def nonnegative_on_box(p, n):
    b, d = bernstein(p, n)
    return min(b.values(), default=0) >= 0, d, min(b.values(), default=0)


def nonnegative_on_orthant(p):
    return min(p.values(), default=0) >= 0


# ---- 1. Review 82, Lemma 1: the purity criterion ----------------------------------------------------------------

def lemma1_identity():
    """(1+b)^2 (1+a^2) - (1+a)^2 (1+b^2) = 2 (b-a) (1 - a b)"""
    a, b, one = var(0, 2), var(1, 2), const(1, 2)
    left = add(mul(power(add(one, b), 2, 2), add(one, mul(a, a))), neg(mul(power(add(one, a), 2, 2), add(one, mul(b, b)))))
    right = scale(mul(add(b, neg(a)), add(one, neg(mul(a, b)))), 2)
    return add(left, neg(right)), left


# ---- 2. Review 82, Lemma 3: the time step ------------------------------------------------------------------------

def lemma3_identity():
    """2 rho^2 (1 + m y^2) - 2 m y^2 (1 + rho^2) = 2 (rho^2 - m y^2), and with m = 1 + n, rho = m y + s
    the right side is m y^2 n + 2 m y s + s^2, which has no negative coefficient"""
    n = 4                                                                      # variables: m, y, rho, s, k
    m, y, rho, s = (var(i, n) for i in range(4)); one = const(1, n)
    left = add(scale(mul(mul(rho, rho), add(one, mul(m, mul(y, y)))), 2), neg(scale(mul(m, mul(y, y), add(one, mul(rho, rho))), 2)))
    right = scale(add(mul(rho, rho), neg(mul(m, mul(y, y)))), 2)
    gap = add(left, neg(right))
    # substitute m = 1 + k, rho = m y + s into rho^2 - m y^2
    k = var(4, 5); y5, s5, one5 = var(1, 5), var(3, 5), const(1, 5); m5 = add(one5, k); r5 = add(mul(m5, y5), s5)
    expanded = add(mul(r5, r5), neg(mul(m5, mul(y5, y5))))
    return gap, expanded


# ---- 3. Review 89, Lemma 4: the constant 29/25 -------------------------------------------------------------------
# H(r) = [(1 - r/2 + r^2/3)(1 + r^2) + r log(1/r)] (1 + r) / (1 - r) <= 29/25 for 0 < r <= 3/100.
# Transcendental inputs, used as hypotheses: log(1+r) <= r - r^2/2 + r^3/3 for r >= 0, and r log(1/r) <= P0 for
# 0 < r <= 3/100, with P0 = (3/100) log(100/3) < 1053/10000.
# Substitute r = 3u/100 and (r log(1/r)) = 1053 w / 10000 with u, w in [0,1], and clear denominators by 6 * 10^8.

def lemma4_polynomial(top=3, cap=1053, tau=29):
    u, w, one = var(0, 2), var(1, 2), const(1, 2)
    # 6 * (1 - r/2 + r^2/3) = 6 - 3r + 2r^2  -> with r = 3u/100: (6*10^4 - 3*3*10^2*u + 2*9*u^2) / 10^4
    first = add(const(60000, 2), scale(u, -300*top), scale(mul(u, u), 2*top*top))        # 6(1 - r/2 + r^2/3), over 10^4
    sq = add(const(10000, 2), scale(mul(u, u), top*top))                                  # 1 + r^2, over 10^4
    body = add(mul(first, sq), scale(mul(w, const(6*cap, 2)), 10000))                     # 6[(...)(1+r^2) + P], over 10^8
    plus = add(const(100, 2), scale(u, top))                                              # 1 + r, over 100
    minus = add(const(100, 2), scale(u, -top))                                            # 1 - r, over 100
    left = scale(mul(body, plus), 25)                                                     # over 6 * 10^10
    right = scale(mul(minus, const(6*10**8, 2)), tau)                                     # over 6 * 10^10
    return add(right, neg(left))


# ---- 4. Review 82, Lemma 2: the transverse step --------------------------------------------------------------------
# Its proof needs q * 16^(q-1) >= 1 + 377(q-1)/100 for 1 <= q <= 2. With v = q - 1 in [0,1] and the input
# 16^v >= 1 + L v + L^2 v^2 / 2 for v >= 0 (convexity of the exponential), L = log 16 > 27725/10000:
# (1 + v)(1 + L v + L^2 v^2 / 2) - (1 + 377 v / 100) >= 0 on [0,1]. Everything is multiplied by 2 * 10^8.

def lemma2_polynomial(ell=27725, slope=377):
    v = var(0, 1); one = const(1, 1)
    series = add(const(2*10**8, 1), scale(v, 2*10**4*ell), scale(mul(v, v), ell*ell))     # 2 10^8 (1 + Lv + L^2v^2/2)
    left = mul(add(one, v), series)
    right = add(const(2*10**8, 1), scale(v, 2*10**6*slope))                               # 2 10^8 (1 + slope v / 100)
    return add(left, neg(right))


# ---- 5. Review 89, Theorem A: the sum of 1/k^2 ----------------------------------------------------------------------
# The proof uses sum over k >= s of 1/k^2 <= 1/(s - 1/2), which follows by telescoping from
# 1/k^2 <= 1/(k - 1/2) - 1/(k + 1/2) = 1/(k^2 - 1/4). Cleared of denominators: 4k^2 - (4k^2 - 1) = 1 > 0.

def telescope_identity():
    k = var(0, 1); one = const(1, 1)
    left = add(scale(mul(k, k), 4), neg(add(scale(mul(k, k), 4), const(-1, 1))))
    return add(left, neg(one))


def main():
    gap, left = lemma1_identity()
    need(not gap, "Lemma 1 identity")
    need(left and len(left) == 4, "Lemma 1 expansion")
    print("R95_R82_LEMMA1|statement=(1+b)^2(1+a^2)-(1+a)^2(1+b^2)=2(b-a)(1-ab)|check=POLYNOMIAL_IDENTITY_OVER_Z"
          "|monomials=%d|difference=0|consequence=G_INCREASING_ON_[0,1]_HENCE_R_LE_r|json=0" % len(left))

    gap, expanded = lemma3_identity()
    need(not gap, "Lemma 3 identity")
    need(nonnegative_on_orthant(expanded), "Lemma 3 positivity")
    print("R95_R82_LEMMA3|statement=2rho^2(1+my^2)-2my^2(1+rho^2)=2(rho^2-my^2)|check=POLYNOMIAL_IDENTITY_OVER_Z"
          "|with=m=1+k,rho=my+s|expansion=my^2k+2mys+s^2|negative_coefficients=0|json=0")

    p = lemma4_polynomial()
    ok, d, low = nonnegative_on_box(p, 2)
    need(ok, "Lemma 4 Bernstein")
    print("R95_R89_LEMMA4|statement=H(r)<=29/25_for_0<r<=3/100|inputs=log(1+r)<=r-r^2/2+r^3/3,r_log(1/r)<=1053/10000"
          "|check=BERNSTEIN_ON_[0,1]^2|degrees=%d,%d|smallest_coefficient=%d|negative=0|json=0" % (d[0], d[1], low))

    ok, d, low = nonnegative_on_box(lemma2_polynomial(), 1)
    need(ok, "Lemma 2 Bernstein")
    print("R95_R82_LEMMA2|statement=q*16^(q-1)>=1+377(q-1)/100_for_1<=q<=2|input=16^v>=1+Lv+L^2v^2/2,L=log16>27725/10000"
          "|check=BERNSTEIN_ON_[0,1]|degree=%d|smallest_coefficient=%d|negative=0|json=0" % (d[0], low))

    need(not clean(telescope_identity()), "telescoping identity")
    print("R95_R89_THEOREM_A|statement=sum_k>=s_1/k^2<=1/(s-1/2)|from=1/k^2<=1/(k-1/2)-1/(k+1/2)=1/(k^2-1/4)"
          "|check=POLYNOMIAL_IDENTITY_OVER_Z|difference=0|json=0")

    bad = 0
    a, b = var(0, 2), var(1, 2)
    bad += bool(clean(add(lemma1_identity()[0], mul(a, b))))                              # the identity with one term added
    bad += not nonnegative_on_orthant(add(lemma3_identity()[1], scale(var(1, 5), -1)))    # the expansion with a negative term
    bad += not nonnegative_on_box(lemma4_polynomial(tau=28), 2)[0]                        # the constant 28/25 is false
    bad += not nonnegative_on_box(lemma4_polynomial(top=5, cap=1498), 2)[0]               # 29/25 fails on 0 < r <= 5/100
    bad += not nonnegative_on_box(add(lemma4_polynomial(), const(-2*10**9, 2)), 2)[0]     # no room to spare
    bad += not nonnegative_on_box(lemma2_polynomial(slope=378), 1)[0]                     # the slope 3.78 is false
    bad += not nonnegative_on_box(lemma2_polynomial(ell=27000), 1)[0]                     # too weak a bound for log 16 (2.7 instead of 2.7725)
    bad += bool(clean(add(telescope_identity(), const(1, 1))))
    need(bad == 8, "controls")
    print("R95_CONTROLS|identity_plus_one_term=REJECTED|expansion_minus_y=REJECTED|constant_too_large=REJECTED"
          "|interval_too_wide=REJECTED|margin_removed=REJECTED|slope_too_large=REJECTED|log16_too_weak=REJECTED"
          "|telescoping_plus_one=REJECTED|rejected=%d/8|json=0" % bad)
    print("R95_SCOPE|certificates=INTEGER_ARITHMETIC_ONLY|solver=NONE|covers=R82_LEMMA1,R82_LEMMA2,R82_LEMMA3,"
          "R89_LEMMA4,R89_THEOREM_A_SUM|not_covered=FULL_THEOREM_A,R85,R88,R90,R91,R93_LEMMAS,R94_THEOREM_D"
          "|second_reviewer=NONE|continuum_mass_gap=OPEN|json=0")


if __name__ == "__main__":
    main()
