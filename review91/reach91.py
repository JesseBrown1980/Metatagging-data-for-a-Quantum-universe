#!/usr/bin/env python3
"""4D SU(2), weight exp(beta sum 1/2 Tr U_p): the box number e(2) = 2 log Z(2;4,4,4) - log Z(4;4,4,4) for 13/20 <= beta <= 17/25.
Against review 90 one ingredient changes: the flux-free weight 1 + x of the 2x2x2x2 torus. Its four periodic directions are opened one after the other
(`peeling`). The sums over all states of high energy against the constant then cancel, and only pairs of two non-constant states remain.
Names follow the note (project review 91). Integers only, units 1/S, rounded up unless the name starts with lo_.
Uses half82.py, reach85.py, reach88.py and reach90.py."""
import itertools

import half82 as h
import reach85 as r
import reach88 as t
import reach90 as z
from half82 import S, ceil, mul, need, over, pw, lo_pw
from reach85 import lo_mul
from reach88 import ipow

K = h.K


def moments(a, b):
    """E |g_1+...+g_a + 2(g'_1+...+g'_b)|^(2k) for independent uniform unit quaternions, integers"""
    row = [1]+[0]*(K-1); f = h.FACT
    for w in [1]*a+[4]*b:
        row = [sum(row[i]*ipow(w, k-i)*(f[k]*f[k+1]//(f[i]*f[i+1]*f[k-i]*f[k-i+1])) for i in range(k+1)) for k in range(K)]
    return row


CUBE = moments(3, 0)


def site(q, n, a, b):
    """E z(beta |g_1+...+g_a + 2(g'_1+...+g'_b)|)^3, beta <= q/n; z(s)^3 = sum CUBE_k (s/2)^(2k)/(k!(k+1)!)"""
    m = moments(a, b); f = h.FACT; tot = sum(ceil(ipow(q, 2*k)*CUBE[k]*m[k]*S, ipow(2*n, 2*k)*f[k]*f[k+1]) for k in range(K))
    num, den = q*q*9*(a+2*b)**2, 4*n*n; need(2*num <= den*K*K, "site tail")
    return tot+2*ceil(ipow(num, K)*S, ipow(den, K)*f[K]*f[K+1])


def kernel(c, q, n, j):
    """sup over fields of the sum of kappa |s|^2 over the neutral states of the 2^3 slice with j open directions, constant included"""
    tot = 0
    for d in range(4-j):
        y = site(q, n, j, d); tot += len(list(itertools.combinations(range(3-j), d)))*mul(y, h.cube_root_up(y))
    return over(ceil(tot, ipow(2, 3-j)), lo_pw(c.lo_z, 24-4*j))


def link(a, i, j):
    """<chi_i| f |chi_j> for labels with i+j < len(a)"""
    return sum((k+1)*a[k] for k in range(abs(i-j), i+j+1, 2))


def tube(c):
    """(2 open, 2 open, 2) from above: trace of W^2, W_ij = a_i^4 <chi_i|f|chi_j>; a label >= 5 adds at most 2*72 u^20 sum (j+1)^2 a_j^4"""
    a = c.a; dims = sum((m+1)**2*pw(a[m], 4) for m in range(6))+72*pw(c.u, 24)
    return sum(mul(pw(a[i], 4), pw(a[j], 4), pw(link(a, i, j), 2)) for i in range(5) for j in range(5))+144*mul(pw(c.u, 20), dims)


def lo_tube(lo):
    """the same from below, labels up to 2"""
    a = lo.a; return sum(lo_mul(lo_pw(a[i], 4), lo_pw(a[j], 4), lo_pw(link(a, i, j), 2)) for i in range(3) for j in range(3))


def lives(state, j):
    """does a state of reach88.STATES use only links and plaquettes of the slice whose directions 0..j-1 are open?"""
    plaq, lines = state
    return all(d >= j for d, _ in lines) and all(x[d] == 0 for normal, x in plaq for d in range(j) if d != normal)


STATES = [[s for s in t.STATES if lives(s, j)] for j in range(4)]
PLAQUETTES = (24, 16, 10, 6)
need([len(s) for s in STATES] == [54, 36, 20, 6], "states"); need([sum(1 for s in v if s[0]) for v in STATES] == list(PLAQUETTES), "plaquettes")


def blocks(sl, mean):
    """for j open directions: bound of the sum of <s|F|t>^2 over the states with E = 4, and the sum of sup |s|^2"""
    ins = sl.insertion; o = (0, 0, 0); X2 = t.X2; line = ins({}, {(0, o): X2}); two = lambda x: ins({}, {(0, o): X2, (0, x): X2})
    face, double, pairs = mean+ins({(0, o): X2}, {}), mean+line+ins({}, {(0, o): t.X4}), {1: mean+2*line+two((0, 1, 0)), 2: mean+2*line+two((0, 1, 1))}; square = lambda v: mul(v, v)

    def diagonal(s):
        plaq, lines = s
        if plaq:
            return square(face), 4
        if len(lines) == 1:
            return square(double), 9
        (_, x), (_, y) = lines; return square(pairs[sum(a != b for a, b in zip(x, y))]), 16
    value = {}
    for (i, s), (k, w) in itertools.combinations(list(enumerate(STATES[0])), 2):
        value[i, k] = square(ins(*t.joined(s, w)))
    out = []
    for v in STATES:
        keep = [i for i, s in enumerate(STATES[0]) if s in v]; need(len(keep) == len(v), "subset"); d = [diagonal(s) for s in v]
        out.append((2*sum(value[p] for p in itertools.combinations(keep, 2))+sum(a for a, _ in d), sum(b for _, b in d)))
    need([b for _, b in out] == [492, 328, 172, 24], "suprema"); return out


def peeling(p, q, n, c1, d1, info):
    """x: the flux-free weight of the 2^4 torus is at most 16 A - 8 B3^2 - 4 B2^2 - 2 B1^2 - B0^2 + R0 + 2 R1 + 4 R2 + 8 R3"""
    c2, c4 = h.Coupling(2*p, 2*q, n), t.Outer(4*p, 4*q, n); u, lo = c1.u, r.Low(p, q, n); w0, w1, w2, _, k, _ = d1; mean = w0+3*w1+4*w2; d2 = t.torus3(c2, c4, 2*q, n)
    front = over(c2.z, lo_pw(c1.lo_z, 2)); u4, u6, u8, u10 = (pw(u, e) for e in (4, 6, 8, 10)); lo_u4, lo_a2 = lo_pw(lo.u, 4), lo_pw(2*lo.u, 2)
    # open cube, open cube with one inserted face, open cube at the doubled coupling, open hypercube
    cube = sum((m+1)**2*pw(c1.a[m], 6) for m in range(6))+98*pw(u, 36); lo_cube = sum((m+1)**2*lo_pw(lo.a[m], 6) for m in range(5))
    b = [2*u]+[ceil(m*c1.a[m-1]+(m+2)*c1.a[m+1], m+1) for m in range(1, 8)]; face = sum((m+1)**2*mul(pw(c1.a[m], 5), b[m]) for m in range(8))+200*pw(u, 39)
    lo_face = sum((m+1)**2*lo_mul(lo_pw(lo.a[m], 5), lo.b[m]) for m in range(5)); square3 = mul(pw(front, 6), sum((m+1)**2*pw(c2.a[m], 6) for m in range(6))+98*pw(c2.u, 36))
    hyper = mul(cube, cube)+6*mul(u4, face, face)+mul(u6, square3-lo_pw(lo_cube, 2)-6*lo_pw(lo_face, 2))
    # flux-free weights of the slices from below, 0 to 3 open directions
    lo_b = [S+8*lo_mul(lo_u4, lo_a2), S+4*lo_mul(lo_u4, lo_a2), lo_tube(lo), lo_cube]
    # E F_j^2 at the doubled coupling
    s4 = c2.even+c2.odd; layer = mul(s4, s4)+mul(pw(c2.u, 4), d2[5])+mul(pw(c2.u, 6), d2[3]-S)
    second = [mul(pw(front, 24), d2[0]+3*d2[1]+4*d2[2]), mul(pw(front, 16), layer), mul(pw(front, 10), tube(c2)), square3]
    rest = []
    for j, (block, sup) in enumerate(blocks(t.Slice(t.Flat(p, q, n), k), mean)):
        ker = kernel(c1, q, n, j)-S; tail = mul(u6, second[j], ker); rest.append(mul(u8, block)+min(2*tail, 2*sup*mul(u10, second[j])+tail))
    info.update(rest=rest, hyper=hyper, lo_b=lo_b)
    return 16*hyper-8*lo_pw(lo_b[3], 2)-4*lo_pw(lo_b[2], 2)-2*lo_pw(lo_b[1], 2)-lo_pw(lo_b[0], 2)+rest[0]+2*rest[1]+4*rest[2]+8*rest[3]-S


def cell(p, q, n):
    """upper bound of exp e(2) for all couplings in [p/n, q/n]"""
    ys, d1, mean, gap, (c1, info) = t.base(p, q, n); lo = r.Low(p, q, n); one, _ = r.lows(c1, lo, mean, ceil(gap, 2)); two = z.lo_free4(c1, lo, t.Flat(p, q, n), d1)
    x = peeling(p, q, n, c1, d1, info); up = r.upper((x,)+tuple(ys[1:]), one, two); cube, lo_hyp = r.small(c1, lo)
    den = mul(pw(cube, 256), pw(r.ring(c1), 64), pw(r.slab(c1, d1), 16), pw(r.cube3(d1), 4)); lo_box = lo_pw(lo_hyp, 256)*S//den
    info.update(old=ys[0], x=x); return up, lo_box, over(mul(up, up), lo_box), info


PARTS = [(359, 835, 1000, [4160, 4178, 4200, 4226, 4248, 4266, 4281, 4293, 4303, 4311, 4318, 4320]), (408, 91, 100, [4320, 4332, 4342, 4350, 4352])]


def main():
    r.doubling_factor()
    need(PARTS[0][3][0]*20 == 13*6400 and PARTS[0][3][-1]*40 == 27*6400 and PARTS[1][3][0] == PARTS[0][3][-1] and PARTS[1][3][-1]*25 == 17*6400, "cover")
    for e2, rate, unit, edges in PARTS:
        need(all(p < q for p, q in zip(edges, edges[1:])), "cover inside")
        for p, q in zip(edges, edges[1:]):
            up, lo_box, v, i = cell(p, q, 6400); need(v <= h.exp_down(e2, 10000), "cell %d" % p)
            print("CELL|beta=[%d/6400,%d/6400]|x_1e9<=%d|before=%d|upper-1_1e6<=%d|lower-1_1e6>=%d|exp(e2)-1_1e6<=%d|PASS"
                  % (p, q, ceil(i["x"]*10**9, S), ceil(i["old"]*10**9, S), ceil((up-S)*10**6, S), (lo_box-S)*10**6//S, ceil((v-S)*10**6, S)))
        print("BOX|beta in [%d/6400,%d/6400]|e(2)<=%d/10000" % (edges[0], edges[-1], e2))
        print("GAP|e(2)<=%d/10000|lambda1/lambda0<=%d/%d on every cubic slice of side 2n, n>=2|single_steps_to_n=%d" % (e2, rate, unit, r.rate(e2, rate, unit)))
    print("RESULT|SU(2), d=4, 13/20<=beta<=17/25|PASS")


if __name__ == "__main__":
    main()
