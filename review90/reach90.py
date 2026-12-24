#!/usr/bin/env python3
"""4D SU(2), weight exp(beta sum 1/2 Tr U_p): the box number e(2) = 2 log Z(2;4,4,4) - log Z(4;4,4,4) for 16/25 <= beta <= 33/50.
Against review 88 one ingredient changes: the lower bound of the flux-free weight of the torus (4,4,2,2), which kept 64 of its 256 cubes, now keeps all of them
to leading order. Names follow the note (project review 90).
Integers only, units 1/S, rounded up unless the name starts with lo_. Uses half82.py, reach85.py and reach88.py."""
import half82 as h
import reach85 as r
import reach88 as t
from half82 import S, ceil, mul, need, over, pw, lo_pw
from reach85 import lo_mul


def product2(A, B):
    return [[sum(mul(A[i][k], B[k][j]) for k in (0, 1)) for j in (0, 1)] for i in (0, 1)]


def insertions(c1, lo, flat, d1):
    """lower bounds of |E F chi_1(p)| on the slice (4,2,2) with any centre twist: p in the 2x2 plane, p containing the long side"""
    _, _, _, ef2, k, _ = d1; u = c1.u; u2, u4 = pw(u, 2), pw(u, 4)
    beta = sum(mul(pw(c1.a[m], 3), ceil(m*c1.a[m-1]+(m+2)*c1.a[m+1], m+1)) for m in (1, 3, 5, 7))+4*pw(u, 26)          # as in reach85.lows
    lo_mu, mu, lo_nu, nu = S-c1.odd, c1.s4, 2*lo.u-beta, c1.plaq; need(lo_nu > 0, "leading term")
    var = ef2-lo_pw(lo_mu, 2); norm = flat.content({(0, 0): t.X1}, {}, {}, True); root = t.root_up
    c, d, dd, ee = root(mul(u4, var)), root(mul(u4, norm)), root(mul(u2, k, ef2)), root(mul(u2, k, norm))
    M = [[mu, c], [c, dd]]; full = product2([[nu, d], [d, ee]], product2(M, product2(M, M))); rest = full[0][0]+full[1][1]-nu*mu*mu*mu//S**3
    b1 = ceil(S+3*c1.a[2], 2); need(b1 >= mul(S+u2, u2) and b1 >= 2*u2, "largest entry of the changed kernel")
    return lo_mul(lo_nu, lo_mu, lo_mu, lo_mu)-rest, 2*lo_mul(lo.u, lo_pw(lo_mu, 4))-mul(b1, u, k, ef2, mul(u2, k, ef2))


def lo_free4(c1, lo, flat, d1):
    """lower bound of the flux-free weight of the torus (4,4,2,2): (w + u^4 (16 pa^2 + 32 pb^2)/v)^4, w for the torus (4,2,2) as in reach85"""
    w0, w1, w2 = d1[:3]; v = pw(w0+w1, 2)+2*pw(w1+w2, 2)+pw(2*w2, 2); lo_a, lo_b = insertions(c1, lo, flat, d1); lo_u4 = lo_pw(lo.u, 4)
    need(lo_a > 0 and lo_b > 0, "insertions stay positive"); lo_w = lo_pw(S+4*lo_mul(lo_u4, lo_pw(2*lo.u, 2))*S//c1.s4, 4)
    return lo_pw(lo_w+lo_mul(lo_u4, 16*lo_pw(lo_a, 2)+32*lo_pw(lo_b, 2))*S//v, 4)


def cell(p, q, n):
    """upper bound of exp e(2) for all couplings in [p/n, q/n]"""
    ys, d1, mean, gap, (c1, _) = t.base(p, q, n); lo = r.Low(p, q, n); one, old = r.lows(c1, lo, mean, ceil(gap, 2)); two = lo_free4(c1, lo, t.Flat(p, q, n), d1)
    up = r.upper(ys, one, two); cube, lo_hyp = r.small(c1, lo)
    den = mul(pw(cube, 256), pw(r.ring(c1), 64), pw(r.slab(c1, d1), 16), pw(r.cube3(d1), 4)); lo_box = lo_pw(lo_hyp, 256)*S//den
    return up, lo_box, over(mul(up, up), lo_box), one, old, two


PARTS = [(359, 835, 1000, [2048, 2060, 2069, 2075, 2080]), (408, 91, 100, [2080, 2092, 2101, 2107, 2112])]


def main():
    r.doubling_factor()
    need(PARTS[0][3][0]*25 == 16*3200 and PARTS[0][3][-1]*20 == 13*3200 and PARTS[1][3][0] == PARTS[0][3][-1] and PARTS[1][3][-1]*50 == 33*3200, "cover")
    for e2, rate, unit, edges in PARTS:
        need(all(p < q for p, q in zip(edges, edges[1:])), "cover inside")
        for p, q in zip(edges, edges[1:]):
            up, lo_box, v, one, old, two = cell(p, q, 3200); need(v <= h.exp_down(e2, 10000), "cell")
            print("CELL|beta=[%d/3200,%d/3200]|free4222-1_1e6>=%d|free4422-1_1e6>=%d|before=%d|upper-1_1e6<=%d|lower-1_1e6>=%d|exp(e2)-1_1e6<=%d|PASS"
                  % (p, q, (one-S)*10**6//S, (two-S)*10**6//S, (old-S)*10**6//S, ceil((up-S)*10**6, S), (lo_box-S)*10**6//S, ceil((v-S)*10**6, S)))
        print("BOX|beta in [%d/3200,%d/3200]|e(2)<=%d/10000" % (edges[0], edges[-1], e2))
        print("GAP|e(2)<=%d/10000|lambda1/lambda0<=%d/%d on every cubic slice of side 2n, n>=2|single_steps_to_n=%d" % (e2, rate, unit, r.rate(e2, rate, unit)))
    print("RESULT|SU(2), d=4, 16/25<=beta<=33/50|PASS")


if __name__ == "__main__":
    main()
