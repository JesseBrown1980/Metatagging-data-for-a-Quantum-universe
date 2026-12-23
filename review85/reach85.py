#!/usr/bin/env python3
"""4D SU(2), weight exp(beta sum 1/2 Tr U_p): the box number e(2) = 2 log Z(2;4,4,4) - log Z(4;4,4,4) for 1/2 <= beta <= 57/100.
Upper half: 2x2x2x2 torus as in review 82, with the states E = 4 taken out in every charge sector and better lower bounds of the flux-free weights.
Lower half: closed formulas for one open hypercube, one open cube, a ring of four cubes, and upper bounds for a slab and for the 4x4x4 torus.
Names follow the note (project review 85). Integers only, units 1/S, rounded up unless the name starts with lo_. Uses half82.py (review 82)."""
import half82 as h
from half82 import S, ceil, mul, need, over, pw, lo_pw


def lo_mul(*v):
    r = S
    for x in v:
        r = r*x//S
    return r


class Low:
    """lower bounds of a_m, b_m valid for all couplings in [p/n, q/n]"""
    def __init__(self, p, q, n):
        z = h.series(q, n, 1, True)
        self.a = [S]+[p**m*h.series(p, n, m + 1, False)*S//((2*n)**m*z) for m in range(1, 6)]
        self.b = [2*self.a[1]]+[(m*self.a[m - 1]+(m + 2)*self.a[m + 1])//(m + 1) for m in range(1, 5)]
        self.u = self.a[1]


def slice3(c1, c2, q, n):
    """2^3 torus at coupling c1 (c2 = doubled coupling): W0, w1, w2, E F2^2, B2 - 1"""
    u = c1.u; ef2 = mul(pw(over(c2.z, lo_pw(c1.lo_z, 2)), 4), c2.s4); k = over(h.walk(q, n, 2), lo_pw(c1.lo_z, 8))-S; db = c1.s4-S
    u4, u6, u8 = pw(u, 4), pw(u, 6), pw(u, 8)
    qq = 4*mul(c1.plaq, c1.plaq)+2*mul(c1.pair, c1.pair)+4*mul(db, db)
    w0 = mul(c1.even, c1.even)+mul(c1.odd, c1.odd)+2*mul(u4, qq)+2*mul(u6, ef2)+mul(ef2, 84*u8+2*mul(u6, k))
    w1 = mul(u4, 2*mul(c1.s4+db, c1.s4+db)+2*mul(c1.pair, c1.pair))+16*mul(u6, ef2)+mul(ef2, 16*u8+2*mul(u6, k))
    w2 = mul(ef2, 80*u8+2*mul(u6, k))
    return w0, w1, w2, ef2, k, qq


def base(c1, c2, c4, q, n):
    """x, y1, y2, y3 on the 2^4 torus, and the 2^3 data"""
    u = c1.u; d1 = slice3(c1, c2, q, n); w0, w1, w2, ef2, k, _ = d1; t0, t1, t2 = slice3(c2, c4, 2*q, n)[:3]
    avv = mul(w0, w0)+3*mul(w1, w1)+4*mul(w2, w2); vmax = w0+3*w1+4*w2
    m = mul(pw(over(c2.z, lo_pw(c1.lo_z, 2)), 24), t0+3*t1+4*t2)
    r = h.walk(q, n, 3); B = over(mul(r, h.cube_root_up(r)), lo_pw(c1.lo_z, 24)); u4, u6, u8 = pw(u, 4), pw(u, 6), pw(u, 8)
    err = mul(ef2, 2*u4+mul(pw(u, 2), k)); ins = lambda v, g: mul(c1.s4, v)+g*err
    p1, q2, qa = ins(c1.plaq, 2), ins(c1.s4-S, 3), ins(c1.pair, 4); qd = 4*mul(pw(u, 2), ef2, 2*S+k)
    q4 = 24*mul(p1, p1)+12*mul(qa, qa)+6*mul(qd, qd)+12*mul(q2, q2); tail = 2*mul(u6, m, B-S)
    x = avv-S+2*mul(u4, q4)+2*mul(u6, m)+492*mul(u8, m)+tail
    m2 = 4*mul(vmax+q2, vmax+q2)+8*mul(qa, qa)+4*mul(qd, qd)
    return (x, mul(u4, m2)+32*mul(u6, m)+64*mul(u8, m)+tail, 288*mul(u8, m)+tail, mul(u6, m, B-S)), d1, vmax, err


def lows(c1, lo, vmax, err):
    """lower bounds of the flux-free weights of the tori (4,2,2,2) and (4,4,2,2)"""
    lo_u4 = lo_pw(lo.u, 4); lo_a2 = lo_pw(2*lo.u, 2)
    beta = sum(mul(pw(c1.a[m], 3), ceil(m*c1.a[m - 1]+(m + 2)*c1.a[m + 1], m + 1)) for m in (1, 3, 5, 7))+4*pw(c1.u, 26)
    lo_p = lo_mul(2*lo.u-beta, S-c1.odd)-2*err; need(2*lo.u > beta and lo_p > 0, "insertion stays positive")
    lo_w = S+8*lo_mul(lo_u4, lo_a2)
    one = lo_pw(lo_w+24*lo_mul(lo_u4, lo_p, lo_p)*S//vmax, 4)
    two = lo_pw(S+4*lo_mul(lo_u4, lo_a2)*S//c1.s4, 16)
    return one, two


def double(U, d, planes, dim, lo_free):
    """doubling step for side d; lo_free <= flux-free weight of the new torus"""
    full = 2**len(planes); thr = lambda f, k: sum(1 << i for i, t in enumerate(planes) if f >> i & 1 and k in t)
    em = thr(full-1, d); bs = [f for f in range(full) if f & em == 0]; N = {}
    for e in [f for f in range(full) if f & ~em == 0]:
        N[e] = sum(mul(U[e | b], U[e | b]) for b in bs)
        for b in bs[1:]:
            N[e | b] = N[e] if e else sum(mul(U[c]+U[c ^ b], U[c]+U[c ^ b]) for c in bs if c < c ^ b)-lo_free
    for f in range(1, full):
        if not any(thr(f, k) == f for k in range(dim)):
            N[f] = min(N[thr(f, k)] for k in range(dim) if thr(f, k))
    return N


def upper(ys, one, two):
    """bound of Z(2;4,4,4), as in review 82, section 7"""
    y = {1: ys[1], 2: ys[2], 3: ys[3]}
    U = {f: y[max(bin(h.through(f, k)).count("1") for k in range(4))] if f else S+ys[0] for f in range(64)}
    N1 = double(U, 1, h.PLANES, 4, one); N2 = double(N1, 2, h.PLANES, 4, two); g = h.bits((0, 1))
    s0 = sum(mul(N1[e | c]+N1[e | c | g], N1[e | c]+N1[e | c | g]) for e in h.span((0, 2), (1, 2)) for c in h.span((0, 3), (1, 3)))
    tot = mul(s0, s0)
    for e in h.span((0, 3), (1, 3), (2, 3))[1:]:
        t = sum(N2[e | b] for b in h.span((0, 1), (0, 2), (1, 2))); tot += mul(t, t)
    return tot


def cube3(d1):
    """bound of Z(4,4,4) in three dimensions from the 2^3 torus"""
    pl = [(0, 1), (0, 2), (1, 2)]; U = {f: d1[0] if f == 0 else d1[1] if f in (1, 2, 4) else d1[2] for f in range(8)}
    for d in (0, 1):
        U = double(U, d, pl, 3, S)
    return sum(mul(U[e]+U[e | 1], U[e]+U[e | 1]) for e in (0, 2, 4, 6))


def slab(c1, d1):
    """bound of Z(2 open,4,4): four sides 4 -> fourth powers of the two flux weights of (2 open,2,2)"""
    u4 = pw(c1.u, 4); r = mul(u4, d1[5])+mul(pw(c1.u, 6), d1[3]-S)
    return pw(mul(c1.even, c1.even)+mul(c1.odd, c1.odd)+r, 4)+pw(2*mul(c1.even, c1.odd)+r, 4)


def ring(c1):
    """bound of Z(2 open,2 open,4): trace of the fourth power of a_i^4 <chi_i|f|chi_j>, labels below 5, plus the rest"""
    N = 5; a = c1.a; w = [[sum((k + 1)*a[k] for k in range(abs(i-j), i+j+1, 2)) for j in range(N)] for i in range(N)]
    T = [[mul(pw(a[i], 4), w[i][j]) for j in range(N)] for i in range(N)]
    mm = lambda X, Y: [[sum(mul(X[i][k], Y[k][j]) for k in range(N)) for j in range(N)] for i in range(N)]
    T4 = mm(mm(T, T), mm(T, T)); one = sum((i + 1)**2*pw(a[i], 4) for i in range(N))+72*pw(c1.u, 20)
    return sum(T4[i][i] for i in range(N))+4*72*mul(pw(c1.u, 20), pw(one, 3))


def small(c1, lo):
    """open cube (upper), open hypercube (lower)"""
    cube = sum((m + 1)**2*pw(c1.a[m], 6) for m in range(6))+2*49*pw(c1.u, 36)
    lo_c = sum((m + 1)**2*lo_pw(lo.a[m], 6) for m in range(5)); lo_c1 = sum((m + 1)**2*lo_mul(lo_pw(lo.a[m], 5), lo.b[m]) for m in range(5))
    return cube, lo_mul(lo_c, lo_c)+6*lo_mul(lo_pw(lo.u, 4), lo_c1, lo_c1)


def cell(p, q, n):
    """upper bound of exp e(2) for all couplings in [p/n, q/n]"""
    c1, c2, c4 = h.Coupling(p, q, n), h.Coupling(2*p, 2*q, n), h.Coupling(4*p, 4*q, n); lo = Low(p, q, n)
    ys, d1, vmax, err = base(c1, c2, c4, q, n); one, two = lows(c1, lo, vmax, err); up = upper(ys, one, two); cube, lo_hyp = small(c1, lo)
    den = mul(pw(cube, 256), pw(ring(c1), 64), pw(slab(c1, d1), 16), pw(cube3(d1), 4)); lo_box = lo_pw(lo_hyp, 256)*S//den
    return ys, up, lo_box, over(mul(up, up), lo_box)


PARTS = [(359, 835, 1000, [(800, 832), (832, 850), (850, 862), (862, 872), (872, 880), (880, 886), (886, 890), (890, 893), (893, 896)]),
         (408, 91, 100, [(896, 900), (900, 903), (903, 905), (905, 907)]+[(k, k + 1) for k in range(907, 912)])]


def rate(e2, N, D):
    """review 82, section 8: e(2) <= e2/10000 gives lambda_1 <= (N/D) lambda_0 on every slice of even side >= 4; returns the last single step"""
    keep = h.E2; h.E2 = e2; r = h.seed(); h.E2 = keep; n = 2
    while True:
        need(r*D**n <= S*N**n, "rate at n = %d" % n)
        if 121*r*D**n <= S*N**n:
            need(121*r <= S, "round"); return n
        s = r
        for _ in range(3):
            s = h.side(s, n)
        r = h.root_down(s**(n+1)*S**n//S**(n+1), n)+1; n += 1; need(n < 1000, "no decay")


def doubling_factor():
    """one round with ratio q <= 2 multiplies a radius r <= 1/24 by at most 11/5 in each transverse step: (1+r)^4 (1+s^2) <= (1+s)^2, s = 11r/5"""
    left = [0]*7
    for i, v in enumerate((1, 4, 6, 4, 1)):
        left[i] += 25*v; left[i + 2] += 121*v
    d = [v-w for v, w in zip([25, 110, 121, 0, 0, 0, 0], left)]              # 25 (1+s)^2 - 25 (1+r)^4 (1+s^2), powers of r
    need(d[0] == 0 and d[1] > 0 and all(v < 0 for v in d[2:]) and sum(v*24**(5-i) for i, v in enumerate(d[1:])) > 0, "factor 11/5")
    need(11**3 < 11*125 and 121 >= 24*5, "three steps stay below r = 1/24")


def main():
    doubling_factor()
    need(all(a[3][-1][1] == b[3][0][0] for a, b in zip(PARTS, PARTS[1:])) and PARTS[0][3][0][0] == 800 and PARTS[-1][3][-1][1] == 912, "cover")
    for e2, N, D, cells in PARTS:
        need(all(a[1] == b[0] and a[0] < a[1] for a, b in zip(cells, cells[1:]+[(cells[-1][1], 0)])), "cover inside")
        for p, q in cells:
            ys, up, lo_box, v = cell(p, q, 1600); need(v <= h.exp_down(e2, 10000), "cell")
            print("CELL|beta=[%d/1600,%d/1600]|x_1e9=%d|y1_1e9=%d|y2_1e9=%d|y3_1e9=%d|upper-1_1e6<=%d|lower-1_1e6>=%d|exp(e2)-1_1e6<=%d|PASS"
                  % ((p, q)+tuple(ceil(t*10**9, S) for t in ys)+(ceil((up-S)*10**6, S), (lo_box-S)*10**6//S, ceil((v-S)*10**6, S))))
        print("BOX|beta in [%d/1600,%d/1600]|e(2)<=%d/10000" % (cells[0][0], cells[-1][1], e2))
        print("GAP|e(2)<=%d/10000|lambda1/lambda0<=%d/%d on every cubic slice of side 2n, n>=2|single_steps_to_n=%d" % (e2, N, D, rate(e2, N, D)))
    print("RESULT|SU(2), d=4, 1/2<=beta<=57/100|PASS")


if __name__ == "__main__":
    main()
