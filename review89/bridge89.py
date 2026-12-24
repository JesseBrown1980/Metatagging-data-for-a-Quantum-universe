#!/usr/bin/env python3
"""Project review 89, CONDITIONAL bridge from one box to the continuum, D = 4: the constants of Theorem A, and the exact rounds beside it.
Theorem A: if s >= 10 and e(s) = 2 log Z(s;2s,2s,2s) - log Z(2s;2s,2s,2s) <= 1/25, then sum_{i>=1} (l_i/l_0)^n <= exp(-n/(5s)) on every slice (2n)^3, n >= s.
The hypothesis for small lattice spacing is OPEN. Integers only, units 1/U."""
U = 10**30


def need(ok, label):
    if not ok:
        raise ArithmeticError(label)


def up(a, b):
    return -(-a//b)


def ipow(x, n):
    need(n >= 0, "exponent"); out = 1
    for _ in range(n):
        out *= x
    return out


def log_ratio(p, q, upper):
    """log(p/q) for q <= p < 2q from 2 atanh((p-q)/(p+q)) = 2 sum x^(2k+1)/(2k+1)"""
    a, b, tot = p-q, p+q, 0
    for k in range(200):
        n, d = 2*U*ipow(a, 2*k+1), ipow(b, 2*k+1)*(2*k+1); tot += up(n, d) if upper else n//d
        if n < d:
            break
    return tot+up(2*U*ipow(a, 2*k+3), ipow(b, 2*k+1)*(b*b-a*a)) if upper else tot


def log(p, q, upper):
    """log(p/q), p >= q, reduced by powers of two"""
    n = 0
    while p >= 2*q:
        q *= 2; n += 1
    return n*log_ratio(2, 1, upper)+log_ratio(p, q, upper)


def tau_holds(p, q, tn, td):
    """H(r) <= tn/td at r = p/q, H(r) = [(1+r/2-r^2/6+r^3/3)(1+r^2) + r(1+r) log(1/r)]/(1-r). H increases on (0,1/e) and bounds h on (0,r]."""
    poly = (6*q**3+3*p*q*q-p*p*q+2*p**3)*(q*q+p*p)                 # times 6 q^5
    left = poly*U+6*p*(q+p)*q**3*log(q, p, True)                    # 6 q^5 (numerator of H), scaled by U
    return left*q*td <= tn*(q-p)*6*q**5*U


def seed_holds(a, b, num, den):
    """log G(a/b) = 2 log(1+a/b) - log(1+(a/b)^2) >= num/den"""
    return 2*log(b+a, b, False)-log(b*b+a*a, b*b, True) >= up(num*U, den)


TAU, SEED = (29, 25), 2042                                                    # tau = 29/25, starting radius 2042/100000


def constants():
    tn, td = TAU; need(tau_holds(3, 100, tn, td), "tau"); need(seed_holds(SEED, 100000, 1, 25), "seed"); y0 = log(100000, SEED, False)
    need(log(3*100000, SEED*100, False) >= up(3*tn*U, 10*td), "radius inside a round stays below 3/100: r0 exp(3 tau/10)")
    need(y0*10*td >= 3*tn*11*U, "radii do not grow: y0 >= 3 tau (1+1/10)")
    mass = y0-up(3*tn*20*U, td*19); need(5*mass >= U, "mass: y0 - 3 tau s/(s-1/2) >= 1/5, s/(s-1/2) <= 20/19")
    # odd sides 2n+1, n >= 5s/2: (mass - 1/5)/s >= 3 tau/(2 n^2) follows from 10 (mass - 1/5) >= 6 tau/25
    need(250*(5*mass-U)*td >= 5*6*tn*U, "odd sides")
    # f(x) = x(1-x)/((1+x)(1+x^2)): the sign of f' is that of 1-2x-2x^2-2x^3+x^4 >= 1-2x-2x^2-2x^3, decreasing, at x = 3/10:
    need(1000-600-180-54 > 0, "f increases on [0,3/10]")
    print("CONSTANTS|tau=%d/%d|seed_radius<=%d/100000|log(1/r0)_1e6>=%d|mass_times_s_1e6>=%d|claimed=1/5|PASS" % (tn, td, SEED, y0*10**6//U, mass*10**6//U))


def root_down(x, n):
    lo, hi = 0, 1 << (x.bit_length()//n+1)
    while hi-lo > 1:
        c = (lo+hi)//2
        if ipow(c, n) <= x:
            lo = c
        else:
            hi = c
    return lo


def rounds(s, last):
    """the exact rounds of review 82 from side s with e(s) = 1/25: log(1/r_n)/n must stay above 1/(5s)"""
    V = 10**24; r = SEED*V//100000; n = s; worst = None
    while n <= last:
        rate = log(V, r, False)*s//n; worst = rate if worst is None else min(worst, rate); need(5*rate >= U, "rounds at n = %d" % n)
        m = n+1; x = r; vn, vm = ipow(V, n), ipow(V, 2*m)
        for _ in range(3):
            low = root_down(ipow(x, 2*m)*vn//vm, n); g_hi = root_down(ipow(V+x, 2*m)*vn//vm, n)+1      # (1+x)^(2m/n) from above
            lo, hi = x-1, V//4
            while hi-lo > 1:
                c = (lo+hi)//2
                if g_hi*(V*V+c*c) <= (V+c)**2*(V+low):
                    hi = c
                else:
                    lo = c
            x = hi
        r = root_down(ipow(x, m)*vn//ipow(V, m), n)+1; n = m
    print("ROUNDS|s=%d|n=%d..%d|smallest_mass_times_s_1e6>=%d|claimed=200000|PASS" % (s, s, last, worst*10**6//U))


def main():
    constants()
    for s, last in ((10, 60), (16, 64), (25, 75)):
        rounds(s, last)
    print("RESULT|IF e(s)<=1/25 with s>=10 THEN gap >= 1/(5s) on every slice (2n)^3, n>=s|HYPOTHESIS_AT_SMALL_SPACING=OPEN|PASS")


if __name__ == "__main__":
    main()
