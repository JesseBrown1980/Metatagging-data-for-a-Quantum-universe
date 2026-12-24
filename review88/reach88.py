#!/usr/bin/env python3
"""4D SU(2), weight exp(beta sum 1/2 Tr U_p): the box number e(2) = 2 log Z(2;4,4,4) - log Z(4;4,4,4) for 14/25 <= beta <= 13/20.
Against review 85: (1) every matrix element <s|F|t> between the 54 lowest neutral states of the 2x2x2 slice, and between winding lines and kinked loops, is
bounded on its own through exact two-dimensional sums; (2) the remainders carry the norm of the inserted function instead of its supremum and separate the four
winding lines of the 2x2 slice; (3) the kernel bound is restricted to one charge sector.
Names follow the note (project review 88). Integers only, units 1/S, rounded up unless the name starts with lo_. Uses half82.py and reach85.py."""
import itertools

import half82 as h
import reach85 as r
from half82 import S, ceil, mul, need, over, pw, lo_pw

N = 25                                                                       # labels 0..N-1 in the two-dimensional sums; the rest is added


def root_up(x):
    """least integer y with (y/S)^2 >= x/S"""
    lo, hi = 0, 1 << ((x*S).bit_length()//2+1)
    while hi-lo > 1:
        c = (lo+hi)//2
        if c*c >= x*S:
            hi = c
        else:
            lo = c
    return hi if x else 0


# ---- class functions as tuples of character coefficients (all >= 0) --------------------------------------------------------------------------

def times(f, g):
    out = [0]*(len(f)+len(g)-1)
    for i, x in enumerate(f):
        for j, y in enumerate(g):
            for k in range(abs(i-j), i+j+1, 2):
                out[k] += x*y
    return tuple(out)


def sup(f):
    return sum((k+1)*x for k, x in enumerate(f))


def element(f, n, m):
    """<chi_n| f |chi_m>"""
    return sum(x for k, x in enumerate(f) if x and abs(n-m) <= k <= n+m and (n+m+k) % 2 == 0)


ONE, X1, X2, X4 = (1,), (0, 1), (0, 0, 1), (0, 0, 0, 0, 1)


class Flat:
    """two-dimensional sums on the 2x2 slice for couplings in [p/n, q/n]; `square` = False for the slice weight F2, True for F2^2"""
    def __init__(self, p, q, n):
        c = h.Coupling(p, q, n); d = h.Coupling(2*p, 2*q, n); self.c, self.u = c, c.u

        def labels(k, lo_z):
            return [S]+[over(ceil(ipow(k*q, m)*h.series(k*q, n, m + 1, True), ipow(2*n, m)), lo_z) for m in range(1, N + 12)]
        self.a = {False: labels(1, c.lo_z), True: labels(2, d.lo_z)}; self.top = {False: c.u, True: d.u}
        self.front = {False: S, True: pw(over(c_up(d), lo_pw(c.lo_z, 2)), 4)}; self.memo = {}

    def hat(self, f, square):
        """coefficients of (plaquette weight) f, divided by dimension"""
        a = self.a[square]
        return [ceil(sum((m+1)*a[m]*x for k, x in enumerate(f) if x for m in range(abs(k-n), k+n+1, 2)), n+1) for n in range(N)]

    def ring(self, first, second, f0, f1, square, areas=(2, 2)):
        """two parallel closed curves carrying f0 and f1; the two annuli between them hold plaquettes with the class functions `first` and `second`,
        filled up with the plain weight to the given areas"""
        key = (tuple(sorted(first)), tuple(sorted(second)), f0, f1, square, areas)
        if key not in self.memo:
            one = self.a[square]; sides = []; need(areas[0]+areas[1] == 4, "area"); weight = sup(f0)*sup(f1)
            for fs, area in zip((first, second), areas):
                side = [pw(one[k], area-len(fs)) for k in range(N)]
                for f in fs:
                    hat = self.hat(f, square); side = [mul(x, y) for x, y in zip(side, hat)]; weight *= sum((k+1)**2*x for k, x in enumerate(f))
                sides.append(side)
            v = sum(mul(sides[0][k], sides[1][m])*element(f0, k, m)*element(f1, m, k) for k in range(N) for m in range(N))
            # a label >= N: both labels are >= N - K, every plaquette contributes at most its weight times u^(label - degree)
            K = min(len(f0), len(f1))-1; power = 4*(N-K)-sum(len(f)-1 for f in tuple(first)+tuple(second)); need(power > 0, "tail")
            self.memo[key] = mul(v+4*(K+1)*weight*pw(self.top[square], power), self.front[square])
        return self.memo[key]

    def content(self, plaq, li, lj, square):
        """bound of |E F2 g| or E F2^2 g^2 for g = class functions of plaquettes {(i,j): f}, lines along i {j: f}, lines along j {i: f}"""
        sq = (lambda f: times(f, f)) if square else (lambda f: f)

        def plain(plaq, lines, swap, fun, square):
            ann = [[fun(f) for k, f in plaq.items() if (k[0] if swap else k[1]) == y] for y in (0, 1)]
            return self.ring(ann[0], ann[1], fun(lines.get(0, ONE)), fun(lines.get(1, ONE)), square)
        if not lj:
            return plain(plaq, li, False, sq, square)
        if not li:
            return plain(plaq, lj, True, sq, square)
        top = lambda lines: product(sup(f) for f in lines.values())
        if square:                                                           # crossing lines: supremum of one direction
            return min(top(lj)**2*plain(plaq, li, False, sq, True), top(li)**2*plain(plaq, lj, True, sq, True))
        two = lambda f: times(f, f)                                          # Cauchy-Schwarz for the probability-like weight F2
        best = root_up(mul(plain(plaq, li, False, two, False), plain({}, lj, True, two, False)))
        if len(li) == len(lj) == 1 and not plaq:                             # one line in each direction: one commutator
            f, g = list(li.values())[0], list(lj.values())[0]
            best = min(best, f[0]*g[0]*S+sup(f)*sup(g)*(sum((m+1)**2*pw(self.a[False][m], 4) for m in range(1, N))+4*N*N*pw(self.u, 4*N)))
        return best


def product(v):
    out = 1
    for x in v:
        out *= x
    return out


def ipow(x, n):
    need(n >= 0, "exponent"); return product([x]*n)


def c_up(c):
    return c.z


# ---- insertions on the 2x2x2 slice ---------------------------------------------------------------------------------------------------------------

def parity(lines):
    return sum(any(f[1::2]) for f in lines.values()) % 2


class Slice:
    """bounds of |E F g| on the 2x2x2 torus with any centre twist, g a product of class functions of plaquettes and winding lines"""
    def __init__(self, flat, k):
        self.flat, self.k, u = flat, k, flat.u; self.u2, self.u4, self.u6 = pw(u, 2), pw(u, 4), pw(u, 6); a = flat.a[False]
        self.b1 = ceil(S+3*a[2], 2); need(self.b1 >= mul(S+self.u2, self.u2) and self.b1 >= 2*self.u2, "largest entry of the changed kernel")

    def rest(self, half, norm):
        """neutral contents: everything except both states constant; the four winding lines of the slice are kept apart"""
        low = []
        for s in half:
            tot = 0
            for y in (0, 1):
                for side in (1, 2):
                    t = list(s); t[side] = dict(s[side]); t[side][y] = times(t[side].get(y, ONE), X1); tot += self.flat.content(*t, True)
            low.append(tot)
        return 2*mul(self.u4, norm)+min(mul(self.u2, self.k, norm), mul(self.u4+2*self.u6, root_up(mul(*low)))+mul(self.u4, self.k, norm))

    def plaquette_rest(self):
        """the remainder of the insertion of one plaquette"""
        half = [({(0, 0): X1}, {}, {}), ({}, {}, {})]
        return self.rest(half, root_up(mul(self.flat.content(*half[0], True), self.flat.content(*half[1], True))))

    def insertion(self, plaq, lines):
        """plaq {(normal, position): f}, lines {(direction, position): f}; the best of the admissible time directions"""
        best = None; flat, u, k = self.flat, self.flat.u, self.k
        for d in range(3):
            if any(e == d for e, _ in lines):
                continue
            steep = [f for (n, _), f in plaq.items() if n != d]              # plaquettes that contain the time direction
            if len(steep) > 1 or (steep and steep[0] != X1):
                continue
            i, j = [t for t in range(3) if t != d]; half = [({}, {}, {}), ({}, {}, {})]
            for (n, x), f in plaq.items():
                if n == d:
                    half[x[d]][0][x[i], x[j]] = f
            for (e, x), f in lines.items():
                half[x[d]][1 if e == i else 2][x[j] if e == i else x[i]] = f
            ch = [(parity(s[1]), parity(s[2])) for s in half]
            if ch[0] != ch[1]:
                return 0                                                     # not neutral: the mean vanishes
            norm = root_up(mul(flat.content(*half[0], True), flat.content(*half[1], True))); w = sum(ch[0])
            main = 0 if w else mul(flat.content(*half[0], False), flat.content(*half[1], False))
            if steep:
                one = mul(S+self.u2, u, self.u2)+2*mul(u, self.u4) if w != 1 else mul(self.b1, u)+2*mul(u, self.u2)
                v = 2*mul(u, main)+mul(norm, one+mul(self.b1, u, k))
            elif w:
                v = mul(norm, 2*(self.u2 if w == 1 else self.u4)+mul(self.u2, k))
            else:
                v = main+self.rest(half, norm)
            best = v if best is None else min(best, v)
        need(best is not None, "a time direction exists")
        return best


SITES = list(itertools.product((0, 1), repeat=3))
STATES = [({(n, x): X1}, {}) for n in range(3) for x in SITES]
for _e in range(3):
    _pos = [x for x in SITES if x[_e] == 0]
    STATES += [({}, {(_e, x): X1, (_e, y): X1}) for x, y in itertools.combinations(_pos, 2)]+[({}, {(_e, x): X2}) for x in _pos]


def joined(s, t):
    out = []
    for a, b in zip(s, t):
        m = dict(a)
        for key, f in b.items():
            m[key] = times(m[key], f) if key in m else f
        out.append(m)
    return out


def block(sl, mean):
    """Q4 = sum <1|F|s>^2 and the sum of <s|F|t>^2 over the 54 states; M2 for the four lines of one direction; lines against kinked loops"""
    ins, flat, k = sl.insertion, sl.flat, sl.k; need(len(STATES) == 54, "states")
    row = [ins(*s) for s in STATES]; q4 = sum(mul(x, x) for x in row)
    off = 2*sum(mul(v, v) for v in (ins(*joined(s, t)) for s, t in itertools.combinations(STATES, 2)))
    o, near, far = (0, 0, 0), (0, 1, 0), (0, 1, 1); line = ins({}, {(0, o): X2}); pq = ins({(0, o): X2}, {}); two = lambda x: ins({}, {(0, o): X2, (0, x): X2})
    square = lambda x: mul(x, x)                                             # chi_1^2 = 1 + chi_2, chi_2^2 = 1 + chi_2 + chi_4
    diag = 24*square(mean+pq)+12*square(mean+line+ins({}, {(0, o): X4}))+12*square(mean+2*line+two(near))+6*square(mean+2*line+two(far))
    pair = lambda x: ins({}, {(0, o): X1, (0, x): X1})
    m2 = 4*square(mean+line)+8*square(pair(near))+4*square(pair(far))
    # a line and a kinked loop of the same plane bound one plaquette on one side and three on the other
    x1 = times(X1, X1); e0 = flat.ring((), (), ONE, ONE, True); s4 = flat.ring((), (), ONE, ONE, False)
    norm = root_up(mul(flat.ring((), (), x1, x1, True, (1, 3)), e0)); same = mul(flat.ring((), (), X1, X1, False, (1, 3)), s4)+mul(norm, 2*sl.u4+mul(sl.u2, k))
    other = mul(flat.ring((), (), x1, ONE, True), sl.u2, 2*S+k)              # different planes: each slice carries one curve, norm of a line
    return q4, off+diag, m2, 32*(square(same)+square(other))


# ---- kernel bounds ---------------------------------------------------------------------------------------------------------------------------------------

def walk(q, n, d, p):
    """E z(2 beta |g_1+...+g_d|)^p, beta <= q/n"""
    K = h.K; row = {0: [1]+[0]*(K-1), 1: [1]*K}
    for m in (2, 3):
        row[m] = [sum(row[m-1][i]*(h.FACT[k]*h.FACT[k+1]//(h.FACT[i]*h.FACT[i+1]*h.FACT[k-i]*h.FACT[k-i+1])) for i in range(k+1)) for k in range(K)]
    tot = sum(ceil(ipow(q, 2*k)*row[d][k]*row[p][k]*S, ipow(n, 2*k)*h.FACT[k]*h.FACT[k+1]) for k in range(K))
    num, den = q*q*max(d, 1)**2*p*p, n*n; need(2*num <= den*K*K, "walk tail")
    return tot+2*ceil(ipow(num, K)*S, ipow(den, K)*h.FACT[K]*h.FACT[K+1])


class Outer:
    """z and the sum of a_m^4 at the couplings [p/n, q/n]; a_m <= u^m because I_{m+1}/I_m decreases in m"""
    def __init__(self, p, q, n):
        self.z = h.series(q, n, 1, True); lo_z = max(S, h.series(p, n, 1, False))
        a = [S]+[over(ceil(ipow(q, m)*h.series(q, n, m + 1, True), ipow(2*n, m)), lo_z) for m in range(1, N)]
        need(2*pw(a[1], 4) <= S, "tail"); self.s4 = sum(pw(x, 4) for x in a)+2*pw(a[1], 4*N)


def neutral2(c, q, n):
    """sup over fields of the sum of kappa |s|^2 over the neutral states of the 2x2 slice, constant included"""
    return over(ceil(walk(q, n, 2, 2)+2*walk(q, n, 1, 2)+S, 4), lo_pw(c.lo_z, 8))


def neutral3(c, q, n):
    """the same on the 2x2x2 slice"""
    w = [walk(q, n, d, 3) for d in (1, 2, 3)]; w = [mul(x, h.cube_root_up(x)) for x in w]
    return over(ceil(w[2]+3*w[1]+3*w[0]+S, 8), lo_pw(c.lo_z, 24))


# ---- flux weights ----------------------------------------------------------------------------------------------------------------------------------------

def torus3(c1, c2, q, n):
    """2^3 torus: weights without flux, with one, with two or three planes; E F2^2, B2 - 1, Q2"""
    u = c1.u; ef2 = mul(pw(over(c2.z, lo_pw(c1.lo_z, 2)), 4), c2.s4); k = over(h.walk(q, n, 2), lo_pw(c1.lo_z, 8))-S; free = neutral2(c1, q, n)
    k0, ke = min(k, free-S), min(k, free); u4, u6, u8, u10 = pw(u, 4), pw(u, 6), pw(u, 8), pw(u, 10); db = c1.s4-S
    q2 = 4*mul(c1.plaq, c1.plaq)+2*mul(c1.pair, c1.pair)+4*mul(db, db)
    rest = lambda states, kk: states*u8+min(2*mul(u6, kk), 2*states*u10+mul(u6, kk))
    w0 = mul(c1.even, c1.even)+mul(c1.odd, c1.odd)+2*mul(u4, q2)+2*mul(u6, ef2-S)+mul(ef2, rest(84, k0))
    w1 = mul(u4, 2*mul(c1.s4+db, c1.s4+db)+2*mul(c1.pair, c1.pair))+16*mul(u6, ef2)+mul(ef2, rest(16, ke))
    return w0, w1, mul(ef2, rest(80, ke)), ef2, k, q2


def base(p, q, n):
    c1, c2, c4 = h.Coupling(p, q, n), h.Coupling(2*p, 2*q, n), Outer(4*p, 4*q, n); u = c1.u; flat = Flat(p, q, n)
    d1 = torus3(c1, c2, q, n); w0, w1, w2, ef2, k, _ = d1; t0, t1, t2 = torus3(c2, c4, 2*q, n)[:3]
    avv = mul(w0, w0)+3*mul(w1, w1)+4*mul(w2, w2); mean = w0+3*w1+4*w2; m = mul(pw(over(c2.z, lo_pw(c1.lo_z, 2)), 24), t0+3*t1+4*t2)
    b3 = h.walk(q, n, 3); full = over(mul(b3, h.cube_root_up(b3)), lo_pw(c1.lo_z, 24))-S; free = neutral3(c1, q, n); k0, ke = min(full, free-S), min(full, free)
    sl = Slice(flat, k); q4, low, m2, lk = block(sl, mean); u4, u6, u8, u10 = pw(u, 4), pw(u, 6), pw(u, 8), pw(u, 10)
    rest = lambda states, kk: min(2*mul(u6, m, kk), 2*states*mul(u10, m)+mul(u6, m, kk))
    x = avv-S+2*mul(u4, q4)+2*mul(u6, m-S)+min(mul(u8, low), 492*mul(u8, m))+rest(492, k0)
    y1 = mul(u4, m2)+2*mul(u6, lk)+32*mul(u8, m)+64*mul(u8, m)+rest(64, ke)
    ys = x, y1, 288*mul(u8, m)+rest(288, ke), mul(u6, m, ke)
    return ys, d1, mean, sl.plaquette_rest(), (c1, dict(q4=q4, low=low, m2=m2, lk=lk, m=m, k0=k0, ke=ke))


def cell(p, q, n):
    """upper bound of exp e(2) for all couplings in [p/n, q/n]"""
    ys, d1, mean, gap, (c1, info) = base(p, q, n); lo = r.Low(p, q, n); one, two = r.lows(c1, lo, mean, ceil(gap, 2)); up = r.upper(ys, one, two); cube, lo_hyp = r.small(c1, lo)
    den = mul(pw(cube, 256), pw(r.ring(c1), 64), pw(r.slab(c1, d1), 16), pw(r.cube3(d1), 4)); lo_box = lo_pw(lo_hyp, 256)*S//den
    return ys, up, lo_box, over(mul(up, up), lo_box), info


PARTS = [(359, 835, 1000, [1792, 1870, 1926, 1964, 1989, 2006, 2020, 2031, 2039, 2044, 2048]),
         (408, 91, 100, [2048, 2057, 2063, 2069, 2073, 2076, 2078, 2080])]


def main():
    r.doubling_factor()
    need(PARTS[0][3][0]*25 == 14*3200 and PARTS[0][3][-1]*25 == 16*3200 and PARTS[1][3][0] == PARTS[0][3][-1] and PARTS[1][3][-1]*20 == 13*3200, "cover")
    for e2, rate, unit, edges in PARTS:
        need(all(p < q for p, q in zip(edges, edges[1:])), "cover inside")
        for p, q in zip(edges, edges[1:]):
            ys, up, lo_box, v, info = cell(p, q, 3200); need(v <= h.exp_down(e2, 10000), "cell")
            print("CELL|beta=[%d/3200,%d/3200]|x_1e9=%d|y1_1e9=%d|y2_1e9=%d|y3_1e9=%d|block_1e3=%d|upper-1_1e6<=%d|lower-1_1e6>=%d|exp(e2)-1_1e6<=%d|PASS"
                  % ((p, q)+tuple(ceil(t*10**9, S) for t in ys)+(ceil(info["low"]*1000, S), ceil((up-S)*10**6, S), (lo_box-S)*10**6//S, ceil((v-S)*10**6, S))))
        print("BOX|beta in [%d/3200,%d/3200]|e(2)<=%d/10000" % (edges[0], edges[-1], e2))
        print("GAP|e(2)<=%d/10000|lambda1/lambda0<=%d/%d on every cubic slice of side 2n, n>=2|single_steps_to_n=%d" % (e2, rate, unit, r.rate(e2, rate, unit)))
    print("RESULT|SU(2), d=4, 14/25<=beta<=13/20|PASS")


if __name__ == "__main__":
    main()
