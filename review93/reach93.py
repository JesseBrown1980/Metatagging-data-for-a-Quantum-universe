#!/usr/bin/env python3
"""4D SU(2), weight exp(beta sum 1/2 Tr U_p): the box number e(2) = 2 log Z(2;4,4,4) - log Z(4;4,4,4) for 17/25 <= beta <= 59/80.
Against review 91 the remainders change: the sum over two states of high energy carries the squares of the kernel eigenvalues, and a state of low energy enters
through its mean with the weight F^2 instead of its supremum. Names follow the note (project review 93). Integers only, units 1/S, rounded up unless the name
starts with lo_. Uses half82.py, reach85.py, reach88.py, reach90.py and reach91.py."""
import collections
import itertools

import half82 as h
import reach85 as r
import reach88 as t
import reach90 as z
import reach91 as w
from half82 import S, ceil, mul, need, over, pw, lo_pw
from reach88 import X1, X2, root_up, times

SQ = times(X1, X1)                                                           # chi_1^2


def raised(x, n):
    """plain integer x*x*...*x"""
    out = 1
    for _ in range(n):
        out *= x
    return out


# ---- states with energy 4 and 6, by enumeration of the labels on the links ---------------------------------------------------------------------

def networks(dim, total):
    """all label sets with sum `total` on the links of the torus of side 2 that allow a gauge invariant state: list of (labels, invariants)"""
    sites = list(itertools.product((0, 1), repeat=dim)); links = [(d, x) for d in range(dim) for x in sites]
    ends = [(x, tuple(v ^ (i == d) for i, v in enumerate(x))) for d, x in links]; out = []

    def invariants(labels):
        row = {0: 1}
        for m in labels:
            new = collections.Counter()
            for a, c in row.items():
                for k in range(abs(a-m), a+m+1, 2):
                    new[k] += c
            row = new
        return row.get(0, 0)

    def partitions(left, top):
        if left == 0:
            yield ()
        for k in range(min(left, top), 0, -1):
            for rest in partitions(left-k, k):
                yield (k,)+rest

    def place(groups, free):
        if not groups:
            yield {}
            return
        k, c = groups[0]
        for chosen in itertools.combinations(free, c):
            for rest in place(groups[1:], [v for v in free if v not in chosen]):
                yield {**{v: k for v in chosen}, **rest}
    for p in partitions(total, total):
        for q in place(sorted(collections.Counter(p).items(), reverse=True), list(range(len(links)))):
            at = collections.defaultdict(list)
            for v, m in q.items():
                for x in ends[v]:
                    at[x].append(m)
            if all(sum(v) % 2 == 0 for v in at.values()):
                n = 1
                for v in at.values():
                    n *= invariants(v)
                if n:
                    out.append(({links[v]: m for v, m in q.items()}, n))
    return out


def charges(q, dim):
    return tuple(sum(m for (d, x), m in q.items() if d == e and x[d] == 1) % 2 for e in range(dim))


def kind(q, n):
    """labels in decreasing order, number of closed straight lines (both links of a line occupied), number of independent states"""
    return tuple(sorted(q.values(), reverse=True)), sum(1 for (d, x) in q if x[d] == 0 and (d, x[:d]+(1,)+x[d+1:]) in q), n


def census(dim, total, sector, opened=0):
    return dict(collections.Counter(kind(q, n) for q, n in networks(dim, total) if charges(q, dim) == sector and all(d >= opened or x[d] == 0 for d, x in q)))


I6, I4, TWO = (1,)*6, (1,)*4, (2, 1, 1, 1, 1)
NEUTRAL6 = [{(I6, 0, 1): 128, (I6, 1, 1): 96, (TWO, 1, 1): 96, (TWO, 2, 1): 48}, {(I6, 0, 1): 64, (I6, 1, 1): 48, (TWO, 1, 1): 48, (TWO, 2, 1): 24},
            {(I6, 0, 1): 32, (I6, 1, 1): 16, (TWO, 1, 1): 16, (TWO, 2, 1): 8}, {(I6, 0, 1): 16}]


def check_census():
    """the numbers used below"""
    need([census(3, 6, (0, 0, 0), j) for j in range(4)] == NEUTRAL6, "neutral, energy 6")
    need(census(3, 4, (0, 0, 0)) == {(I4, 0, 1): 24, (I4, 2, 1): 18, ((2, 2), 1, 1): 12}, "neutral, energy 4")
    need(census(3, 2, (1, 0, 0)) == {((1, 1), 1, 1): 4} and census(3, 4, (1, 0, 0)) == {(I4, 0, 1): 16}, "one charge, energy 2 and 4")
    need(census(3, 6, (1, 0, 0)) == {(I6, 0, 1): 128, (I6, 1, 1): 64, (I6, 1, 2): 32, (I6, 3, 1): 12, (I6, 3, 2): 32, (I6, 3, 4): 8, (TWO, 1, 1): 64,
                                    ((2, 2, 1, 1), 2, 1): 28, ((2, 2, 1, 1), 2, 2): 16, ((3, 3), 1, 1): 4}, "one charge, energy 6")
    need(census(3, 4, (1, 1, 0)) == {(I4, 0, 1): 8, (I4, 2, 1): 8, (I4, 2, 2): 8}, "two charges, energy 4")
    need(census(3, 6, (1, 1, 0)) == {(I6, 0, 1): 128, (I6, 1, 1): 32, (I6, 1, 2): 64, (TWO, 1, 1): 32, (TWO, 2, 1): 16}, "two charges, energy 6")
    need(census(3, 6, (1, 1, 1)) == {(I6, 0, 1): 128, (I6, 1, 2): 96, (I6, 3, 1): 8, (I6, 3, 2): 24, (I6, 3, 4): 24, (I6, 3, 5): 8}, "three charges, energy 6")
    need(not census(3, 2, (0, 0, 0)) and not census(3, 2, (1, 1, 0)) and not census(3, 2, (1, 1, 1)) and not census(3, 4, (1, 1, 1)), "no lower states")
    need(census(2, 4, (0, 0)) == {(I4, 0, 1): 4, (I4, 2, 1): 2, ((2, 2), 1, 1): 4} and census(2, 2, (1, 0)) == {((1, 1), 1, 1): 2}
         and census(2, 4, (1, 0)) == {(I4, 0, 1): 4} and census(2, 4, (1, 1)) == {(I4, 0, 1): 4, (I4, 2, 2): 4}
         and not census(2, 2, (0, 0)) and not census(2, 2, (1, 1)), "states of the 2x2 slice")


# ---- means with the weight F^2 -----------------------------------------------------------------------------------------------------------------------

class Doubled(t.Flat):
    """the two-dimensional sums of review 88 at the coupling 2 beta (`square` False) and 4 beta (True)"""
    def __init__(self, p, q, n):
        c, d = h.Coupling(2*p, 2*q, n), t.Outer(4*p, 4*q, n); lo_z = {2: c.lo_z, 4: max(S, h.series(4*p, n, 1, False))}

        def labels(k):
            return [S]+[over(ceil(raised(k*q, m)*h.series(k*q, n, m+1, True), raised(2*n, m)), lo_z[k]) for m in range(1, t.N+12)]
        self.c, self.u, self.a = c, c.u, {False: labels(2), True: labels(4)}; self.top = {False: c.u, True: self.a[True][1]}
        self.front = {False: S, True: pw(over(d.z, lo_pw(c.lo_z, 2)), 4)}; self.memo = {}

    def total(self, square, area):
        """sum of (m+1)^2 a_m^area over m >= 1"""
        a = self.a[square]; need(2*pw(a[1], area) <= S, "tail"); return sum((m+1)**2*pw(a[m], area) for m in range(1, t.N))+4*t.N**2*pw(a[1], area*t.N)


class Means:
    """T(g) >= Tr (A K A K), A = G g, for the weight G of the 2x2 slice at coupling 2 beta and a function g >= 0 with mean 1. Then
    E F^2 |s|^2 <= front^plaquettes sqrt(T(g0) T(g1)) if |s|^2 = g0 g1 with g0, g1 on the two layers"""
    def __init__(self, p, q, n):
        f = self.flat = Doubled(p, q, n); v = f.u; self.v4, self.v6, v8 = pw(v, 4), pw(v, 6), pw(v, 8); free = t.neutral2(f.c, 2*q, n); high = mul(self.v6, free)
        self.h0, self.h1, self.h2 = 48*v8+36*pw(f.a[False][2], 4)+mul(self.v6, free-S), 16*v8+high, 80*v8+high
        self.disk, self.disk2 = S+f.total(False, 4), mul(f.front[True], S+f.total(True, 4)); self.strip = f.total(False, 2)
        c = self.curve; self.apart, self.both = c({}, {0: X1, 1: X1}), c({}, {0: SQ, 1: SQ})
        d = 2*pw(c({}, {0: SQ}), 2)+2*pw(self.apart, 2); k = 2*c({}, {0: X1}, True); self.one = self.trace(c({}, {}), c({}, {}, True), 2*d, 2*k)

    def curve(self, plaq, lines, square=False):
        return self.flat.content(plaq, lines, {}, square)

    def trace(self, mean, norm, d, k):
        """mean >= E A, norm >= E A^2; d, k: sums over both directions of <l|A|l'>^2 and of the norms of A l for the winding lines l, l'"""
        return mul(mean, mean)+mul(norm, 2*self.v4+self.h0+2*self.h1+self.h2)+mul(self.v4, d)+2*mul(self.v6, k)

    def line(self, g):
        """g(l0) for a straight winding line l0"""
        c = self.curve; e2 = times(g, g)[0]; need(g[0] == 1, "mean 1")
        d = pw(c({}, {0: times(g, SQ)}), 2)+pw(c({}, {0: g, 1: SQ}), 2)+2*pw(c({}, {0: times(g, X1), 1: X1}), 2)
        k = c({}, {0: times(g, X1)}, True)+c({}, {0: g, 1: X1}, True); cross = self.apart+mul(self.strip, self.strip, root_up((e2-1)*S))
        return self.trace(c({}, {0: g}), c({}, {0: g}, True), d+2*pw(self.disk, 2)+2*pw(cross, 2), k+2*e2*self.disk2)

    def plaquette(self):
        """chi_1(p)^2"""
        c = self.curve; p = {(0, 0): SQ}; d = pw(c(p, {0: SQ}), 2)+pw(c(p, {1: SQ}), 2)+2*pw(c(p, {0: X1, 1: X1}), 2)
        k = c(p, {0: X1}, True)+c(p, {1: X1}, True); return self.trace(c(p, {}), c(p, {}, True), 2*d, 2*k)

    def curves(self, e2, e4):
        """any g >= 0 on curves whose complement in the layer is one annulus or one disk, E g = 1, E g^2 <= e2, E g^4 <= e4 (pairs: fractions)"""
        part = lambda x, e: ceil(x*e[0], e[1]); norm = part(self.disk2, e2); g2 = part(self.disk, e2)
        return self.trace(self.disk, norm, 2*(4*mul(g2, self.disk)+2*mul(g2, self.both)), 2*min(8*norm, 2*root_up(mul(part(self.disk2, e4), 2*self.disk2))))


def low_block(sl, mean, rho):
    """for j open directions: bound of the sum of kappa_s kappa_t <s|F|t>^2 / u^8 over the states with E = 4; rho >= kappa/u^4 for a line in the label 2"""
    ins = sl.insertion; o = (0, 0, 0); line = ins({}, {(0, o): X2}); two = lambda x: ins({}, {(0, o): X2, (0, x): X2}); square = lambda v: mul(v, v)
    face, double = mean+ins({(0, o): X2}, {}), mean+line+ins({}, {(0, o): t.X4}); pairs = {1: mean+2*line+two((0, 1, 0)), 2: mean+2*line+two((0, 1, 1))}
    weight = lambda s: rho if not s[0] and len(s[1]) == 1 else S

    def diagonal(s):
        plaq, lines = s
        if plaq:
            return square(face)
        if len(lines) == 1:
            return mul(rho, rho, square(double))
        (_, x), (_, y) = lines; return square(pairs[sum(a != b for a, b in zip(x, y))])
    value = {}
    for (i, s), (k, v) in itertools.combinations(list(enumerate(t.STATES)), 2):
        value[i, k] = mul(weight(s), weight(v), square(ins(*t.joined(s, v))))
    keep = [[i for i, s in enumerate(t.STATES) if s in v] for v in w.STATES]
    return [2*sum(value[p] for p in itertools.combinations(v, 2))+sum(diagonal(t.STATES[i]) for i in v) for v in keep]


COUNT4 = ((24, 18, 12), (16, 12, 8), (10, 6, 4), (6, 0, 0))                  # plaquettes, pairs of parallel lines, lines in the label 2


def cell(p, q, n):
    """upper bound of exp e(2) for all couplings in [p/n, q/n]"""
    ys, d1, mean, gap, (c1, info) = t.base(p, q, n); lo = r.Low(p, q, n); flat = t.Flat(p, q, n); one, _ = r.lows(c1, lo, mean, ceil(gap, 2)); two = z.lo_free4(c1, lo, flat, d1)
    old = {}; w.peeling(p, q, n, c1, d1, old); hyper, lo_b = old["hyper"], old["lo_b"]
    c2, c4 = h.Coupling(2*p, 2*q, n), t.Outer(4*p, 4*q, n); d2 = t.torus3(c2, c4, 2*q, n); u = c1.u; u4, u6, u8, u10, u12 = (pw(u, e) for e in (4, 6, 8, 10, 12))
    f1 = over(c2.z, lo_pw(c1.lo_z, 2)); front = lambda j: pw(f1, w.PLAQUETTES[j]); rho = min(S, over(pw(c1.a[2], 2), lo_pw(lo.u, 4))); rho3 = pw(over(c1.a[3], lo_pw(lo.u, 3)), 4)
    # E F_j^2, as in review 91; for j = 0 the better of two bounds
    m = Means(p, q, n); s4 = c2.even+c2.odd; layer = mul(s4, s4)+mul(pw(c2.u, 4), d2[5])+mul(pw(c2.u, 6), d2[3]-S)
    second = [min(info["m"], mul(front(0), m.one)), mul(front(1), layer), mul(front(2), w.tube(c2)), mul(front(3), sum((i+1)**2*pw(c2.a[i], 6) for i in range(6))+98*pw(c2.u, 36))]
    # E F_j^2 |s|^2 / front(j)
    root = lambda x: root_up(mul(x, m.one)); line = m.line(SQ); v_plaq, v_pair, v_two, v_line, v_loop = root(m.plaquette()), line, root(m.line(times(X2, X2))), root(line), root(m.curves((2, 1), (14, 1)))
    v_cross = root(m.curves((4, 1), (196, 1)))+root(m.curves((20, 9), (22, 1)))
    rest = []
    for j, low in enumerate(low_block(t.Slice(flat, d1[4]), mean, rho)):
        a, b, c = COUNT4[j]; k = NEUTRAL6[j].get; mixed = 2*mul(u10, front(j), a*v_plaq+b*v_pair+c*mul(rho, v_two))
        six = mul(u12, mul(second[j], 4*S*k((I6, 0, 1), 0)+rho*(12*k((TWO, 1, 1), 0)+ceil(16*k((TWO, 2, 1), 0), 3)))+4*k((I6, 1, 1), 0)*mul(front(j), v_line))
        rest.append(mul(u8, low)+mixed+six+mul(u8, second[j], w.kernel(c1, q, n, j)-S))
    x = 16*hyper-8*lo_pw(lo_b[3], 2)-4*lo_pw(lo_b[2], 2)-2*lo_pw(lo_b[1], 2)-lo_pw(lo_b[0], 2)+rest[0]+2*rest[1]+4*rest[2]+8*rest[3]-S
    # one, two and three charges
    m0, f0 = second[0], front(0); far = mul(u8, m0, S+info["k0"]); rho2 = mul(rho, rho)
    y1 = mul(u4, info["m2"])+2*mul(u6, info["lk"])+mul(u8, f0, 8*v_line+16*v_loop)+mul(m0, u12, 5376*S+768*rho+1584*rho2+64*rho3)+far
    y2 = mul(u8, f0, 8*v_pair+8*v_loop+8*v_cross)+mul(m0, u12, 2048*S+ceil(1408*rho, 3))+far; y3 = 6144*mul(m0, u12)+far
    ys = (x, min(y1, ys[1]), min(y2, ys[2]), min(y3, ys[3])); up = r.upper(ys, one, two); cube, lo_hyp = r.small(c1, lo)
    den = mul(pw(cube, 256), pw(r.ring(c1), 64), pw(r.slab(c1, d1), 16), pw(r.cube3(d1), 4)); lo_box = lo_pw(lo_hyp, 256)*S//den
    return up, lo_box, over(mul(up, up), lo_box), dict(ys=ys, rest=rest, old=old["rest"], second=second, one=m.one)


PARTS = [(359, 835, 1000, [8704, 8768, 8824, 8873, 8916, 8954, 8987, 9016, 9045, 9072, 9097, 9120, 9141, 9160, 9178, 9195, 9210, 9224, 9237, 9249, 9260, 9270, 9279, 9287, 9294,
                           9300, 9305, 9310, 9315, 9319, 9323, 9327, 9330, 9333, 9336, 9338, 9340, 9342, 9343, 9344]),
         (408, 91, 100, [9344, 9355, 9365, 9374, 9382, 9389, 9395, 9401, 9406, 9411, 9415, 9419, 9423, 9426, 9429, 9432, 9434, 9436, 9438, 9439, 9440])]


def main():
    r.doubling_factor(); check_census(); print("CENSUS|states with energy 2, 4 and 6 in every charge sector, 0 to 3 open directions|found by enumeration|PASS")
    need(PARTS[0][3][0]*25 == 17*12800 and PARTS[0][3][-1]*100 == 73*12800 and PARTS[1][3][0] == PARTS[0][3][-1] and PARTS[1][3][-1]*80 == 59*12800, "cover")
    for e2, rate, unit, edges in PARTS:
        need(all(p < q for p, q in zip(edges, edges[1:])), "cover inside")
        for p, q in zip(edges, edges[1:]):
            up, lo_box, v, i = cell(p, q, 12800); need(v <= h.exp_down(e2, 10000), "cell %d" % p)
            print("CELL|beta=[%d/12800,%d/12800]|x_1e9<=%d|y1_1e9<=%d|y2_1e9<=%d|y3_1e9<=%d|remainder_1e9<=%d|before=%d|upper-1_1e6<=%d|lower-1_1e6>=%d|exp(e2)-1_1e6<=%d|PASS"
                  % ((p, q)+tuple(ceil(v*10**9, S) for v in i["ys"]+(i["rest"][0], i["old"][0]))+(ceil((up-S)*10**6, S), (lo_box-S)*10**6//S, ceil((v-S)*10**6, S))))
        print("BOX|beta in [%d/12800,%d/12800]|e(2)<=%d/10000" % (edges[0], edges[-1], e2))
        print("GAP|e(2)<=%d/10000|lambda1/lambda0<=%d/%d on every cubic slice of side 2n, n>=2|single_steps_to_n=%d" % (e2, rate, unit, r.rate(e2, rate, unit)))
    print("RESULT|SU(2), d=4, 17/25<=beta<=59/80|PASS")


if __name__ == "__main__":
    main()
