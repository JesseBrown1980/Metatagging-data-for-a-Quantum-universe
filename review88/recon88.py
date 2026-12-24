#!/usr/bin/env python3
"""Separate reconstruction of the numbers of reach88.py: 4D SU(2), weight exp(beta sum 1/2 Tr U_p), 14/25 <= beta <= 13/20. Shares no code with it; elementary
series, state sums and the assembly in twist space come from recon82.py and recon85.py, which share no code with half82.py and reach85.py.

What is done differently:
  - states are sets of links on the 2x2x2 slice, found by enumeration; plaquettes, winding lines and kinked loops are recognised from their links;
  - a two-dimensional mean is evaluated on the regions that a flood fill over the plaquettes finds between the curves, so the areas are derived, not typed in;
  - the kernel bound of one charge sector uses the walk moments of recon82.py;
  - the interval is covered by other cells.
Integers only, units 1/D, upper bounds unless a name ends in _lo."""
import itertools

import recon82 as r
import recon85 as s85
from recon82 import D, need, up, times, power

LABELS = 26


def root2(x):
    """least y with (y/D)^2 >= x/D"""
    y = 1 << ((x*D).bit_length()+1)//2
    while True:
        z = (y+x*D//y)//2
        if z >= y:
            break
        y = z
    return y if y*y >= x*D else y+1


def prod(v):
    out = 1
    for x in v:
        out *= x
    return out


def raised(x, n):
    return prod([x]*n)


# ---- 1. geometry: links, plaquettes, states -------------------------------------------------------------------------------------------------------

SITES = list(itertools.product((0, 1), repeat=3))
LINKS = [(x, k) for x in SITES for k in range(3)]


def step(x, k):
    return tuple(v ^ (i == k) for i, v in enumerate(x))


PLAQ = {}
for _x in SITES:
    for _a, _b in ((0, 1), (0, 2), (1, 2)):
        PLAQ[frozenset(((_x, _a), (step(_x, _a), _b), (step(_x, _b), _a), (_x, _b)))] = 3-_a-_b                     # links -> normal
LINE = {frozenset(((x, k), (step(x, k), k))): k for x in SITES for k in range(3) if x[k] == 0}                      # links -> direction


def charge(curve):
    return tuple(sum(1 for x, k in curve if k == j and x[k] == 0) % 2 for j in range(3))


def closed_sets(size):
    """closed sets of `size` different links in which every site has an even number of them"""
    out = []
    for c in itertools.combinations(LINKS, size):
        deg = {}
        for x, k in c:
            for v in (x, step(x, k)):
                deg[v] = deg.get(v, 0) ^ 1
        if not any(deg.values()):
            out.append(frozenset(c))
    return out


def states():
    """neutral states of energy 4 as {curve: power of chi_1 or label 2}, winding lines and kinked loops of charge (1,0,0)"""
    neutral, kinks = [], []
    for c in closed_sets(4):
        parts = [l for l in LINE if l <= c]
        if c in PLAQ:
            neutral.append({c: (0, 1)})
        elif charge(c) == (0, 0, 0):
            need(len(parts) == 2, "two lines"); neutral.append({p: (0, 1) for p in parts})
        elif charge(c) == (1, 0, 0):
            need(not parts, "one loop"); kinks.append(c)
    neutral += [{l: (0, 0, 1)} for l in LINE]
    need([set(closed_sets(2)) == set(LINE), len(neutral), len(kinks)] == [True, 54, 16], "states"); return neutral, kinks


NEUTRAL, KINKS = states()


# ---- 2. class functions and flat means ------------------------------------------------------------------------------------------------------------

def tensor(f, g):
    out = [0]*(len(f)+len(g)-1)
    for i, j in itertools.product(range(len(f)), range(len(g))):
        for k in range(len(out)):
            if s85.allowed(i, j, k):
                out[k] += f[i]*g[j]
    return tuple(out)


def dim(f):
    return sum(x*(k+1) for k, x in enumerate(f))


def meet(f, n, m):
    return sum(x for k, x in enumerate(f) if s85.allowed(n, m, k))


class Level:
    """a_n and the sums at the couplings between lo and hi; a_n <= u^n because I_{n+1}/I_n decreases in n"""
    def __init__(self, lo, hi):
        p, q = hi; self.z, self.z_lo = r.bessel(1, hi, True), r.bessel(1, lo, False)
        self.a = [D]+[up(up(raised(p, n)*r.bessel(n+1, hi, True), raised(2*q, n)*r.fact(n+1))*D, self.z_lo) for n in range(1, LABELS+12)]
        self.u = self.a[1]; need(2*power(self.u, 4) <= D, "u"); self.four = sum(power(x, 4) for x in self.a[:LABELS])+2*power(self.u, 4*LABELS)


class Flat:
    """means of the 2x2 slice weight (square = 0) and of its square (square = 1)"""
    def __init__(self, c1, c2):
        self.level = c1, c2; self.front = D, power(up(c2.z*D*D, c1.z_lo**2), 4); self.known = {}

    @staticmethod
    def ring(w, sides):
        """regions and curves alternate around a circle: sum over the labels of the regions"""
        here, left, order = 0, list(sides), []
        while left:
            f, e = left.pop(next(i for i, (_, e) in enumerate(left) if here in e)); there = next(iter(e-{here})); order.append((here, f)); here = there
        need(here == 0 and len({x for x, _ in order}) == len(w), "circle"); total = 0; last = order[-1][1]
        for start in range(LABELS):
            row = {start: w[0][start]}
            for (_, f), (reg, _) in zip(order, order[1:]):
                new = {}
                for n, v in row.items():
                    for m in range(max(0, n-len(f)+1), min(LABELS, n+len(f))):
                        x = meet(f, n, m)
                        if x:
                            new[m] = new.get(m, 0)+times(v, w[reg][m])*x
                row = new
            total += sum(v*meet(last, n, start) for n, v in row.items())
        return total

    def mean(self, curves, plaq, square):
        """curves {links: function} winding in one direction and pairwise not crossing, plaq {links: function}; all in one slice"""
        any_link = next(iter(list(curves)+list(plaq)), None)
        if any_link is None:
            faces = [f for f, n in PLAQ.items() if n == 2 and all(x[2] == 0 for x, _ in f)]
        else:
            normal = self.normal; layer = next(iter(any_link))[0][normal]; faces = [f for f, n in PLAQ.items() if n == normal and all(x[normal] == layer for x, _ in f)]
        need(len(faces) == 4 and all(p in faces for p in plaq), "faces"); wall = set().union(*curves) if curves else set(); region = {}
        for f in faces:                                                       # flood fill across links that carry no curve
            if f not in region:
                n = len(set(region.values())); todo = [f]
                while todo:
                    g = todo.pop()
                    if g not in region:
                        region[g] = n; todo += [e for e in faces if (e & g)-wall]
        count = len(set(region.values())); need(count == max(1, len(curves)), "regions"); sides = []
        for c, f in curves.items():
            own = c.difference(*[o for o in curves if o != c]); sides.append((f, {region[g] for g in faces if g & own})); need(len(sides[-1][1]) == min(2, count), "sides")
        inside = [sorted(plaq.get(f, (1,)) for f in faces if region[f] == k) for k in range(count)]
        key = tuple(map(tuple, inside)), tuple(sorted((tuple(sorted(e)), f) for f, e in sides)), square
        if key not in self.known:
            lev = self.level[square]; a = lev.a

            def weight(fs, n):
                out = D
                for f in fs:
                    out = times(out, up(sum(x*sum((m+1)*a[m] for m in range(abs(n-k), n+k+1, 2)) for k, x in enumerate(f) if x), n+1))
                return out
            w = [[weight(fs, n) for n in range(LABELS)] for fs in inside]
            v = self.ring(w, sides) if count > 1 else sum(w[0][n]*prod(meet(f, n, n) for f, _ in sides) for n in range(LABELS))
            # a label >= LABELS: neighbouring labels differ by at most the degree of the curve between them
            deg = [len(f)-1 for f, _ in sides]; every = [f for fs in inside for f in fs]; low = 4*(LABELS-sum(deg))-sum(len(f)-1 for f in every); need(low > 0, "tail")
            rest = 4*prod(2*g+1 for g in deg)*prod(dim(f) for f, _ in sides)*prod(sum(x*(k+1)**2 for k, x in enumerate(f)) for f in every)*power(lev.u, low)
            self.known[key] = times(v+rest, self.front[square])
        return self.known[key]

    def content(self, curves, plaq, normal, square):
        """|E F2 g| or E F2^2 g^2; lines of two directions are separated"""
        self.normal = normal; fun = (lambda f: tensor(f, f)) if square else (lambda f: f); two = lambda f: tensor(f, f)
        way = lambda c: charge(c); kinds = sorted({way(c) for c in curves}); part = [{c: f for c, f in curves.items() if way(c) == k} for k in kinds]
        apply = lambda x, g: {c: g(f) for c, f in x.items()}
        if len(kinds) < 2:
            return self.mean(apply(curves, fun), apply(plaq, fun), square)
        need(len(kinds) == 2, "two directions")
        if square:
            return min(dim(two(f_top(part[1-i])))*self.mean(apply(part[i], fun), apply(plaq, fun), 1) for i in (0, 1))
        best = root2(times(self.mean(apply(part[0], two), apply(plaq, two), 0), self.mean(apply(part[1], two), {}, 0)))
        if len(part[0]) == len(part[1]) == 1 and not plaq:
            f, g = (next(iter(p.values())) for p in part); u = self.level[0].u
            best = min(best, f[0]*g[0]*D+dim(f)*dim(g)*(sum((n+1)**2*power(self.level[0].a[n], 4) for n in range(1, LABELS))+4*LABELS**2*power(u, 4*LABELS)))
        return best


def f_top(part):
    """product of the functions of parallel lines, for its supremum"""
    out = (1,)
    for f in part.values():
        out = tensor(out, f)
    return out


# ---- 3. insertions -----------------------------------------------------------------------------------------------------------------------------------

class Insert:
    def __init__(self, flat, k):
        self.flat, self.k = flat, k; a = flat.level[0].a; u = a[1]; self.p = [power(u, n) for n in range(9)]; self.b1 = up(D+3*a[2], 2)
        need(self.b1 >= times(D+self.p[2], self.p[2]) and self.b1 >= 2*self.p[2], "changed kernel")

    def neutral_rest(self, half, plaq, normal, norm):
        low = []
        for h in (0, 1):
            tot = 0
            for l, k in LINE.items():
                if k != normal and all(x[normal] == h for x, _ in l):
                    c = dict(half[h]); c[l] = tensor(c.get(l, (1,)), (0, 1)); tot += self.flat.content(c, plaq[h], normal, 1)
            low.append(tot)
        p = self.p; return 2*times(p[4], norm)+min(times(p[2], self.k, norm), times(p[4]+2*p[6], root2(times(*low)))+times(p[4], self.k, norm))

    def __call__(self, g):
        """|E F g| for g = {curve: function}, any centre twist"""
        best = None; p, k, u = self.p, self.k, self.p[1]
        for d in range(3):
            along = [c for c in g if any(j == d for _, j in c)]
            if any(c not in PLAQ for c in along) or len(along) > 1 or (along and g[along[0]] != (0, 1)):
                continue
            half, plaq = ({}, {}), ({}, {})
            for c, f in g.items():
                if c not in along:
                    layer = {x[d] for x, _ in c}; need(len(layer) == 1, "one layer"); (plaq if c in PLAQ else half)[layer.pop()][c] = f
            odd = lambda x: tuple(sum(charge(c)[j]*(any(f[1::2])) for c, f in x.items()) % 2 for j in range(3)); ch = [odd(h) for h in half]
            if ch[0] != ch[1]:
                return 0
            c = sum(ch[0]); norm = root2(times(*[self.flat.content(half[h], plaq[h], d, 1) for h in (0, 1)]))
            main = 0 if c else times(*[self.flat.content(half[h], plaq[h], d, 0) for h in (0, 1)])
            if along:
                single = times(self.b1, u)+2*p[3] if c == 1 else times(D+p[2], p[3])+2*p[5]
                v = 2*times(u, main)+times(norm, single+times(self.b1, u, k))
            else:
                v = times(norm, 2*p[2 if c == 1 else 4]+times(p[2], k)) if c else main+self.neutral_rest(half, plaq, d, norm)
            best = v if best is None else min(best, v)
        need(best is not None, "time direction"); return best


def product(*parts):
    out = {}
    for g in parts:
        for c, f in g.items():
            out[c] = tensor(out[c], f) if c in out else f
    return out


def low_states(ins, mean):
    """sum <1|F|s>^2, sum <s|F|t>^2 over the neutral states; lines among themselves; lines against kinked loops"""
    sq = lambda x: times(x, x); q = sum(sq(ins(s)) for s in NEUTRAL); block = 2*sum(sq(ins(product(s, t))) for s, t in itertools.combinations(NEUTRAL, 2))

    def diagonal(s):
        """E F s^2 with the constant part of s^2 split off"""
        full = product(s, s); tot = 0; items = list(full.items())
        for pick in itertools.product(*[[k for k, x in enumerate(f) if x] for _, f in items]):
            c = prod(f[k] for (_, f), k in zip(items, pick)); part = {l: tuple([0]*k+[1]) for (l, _), k in zip(items, pick) if k}
            tot += c*(ins(part) if part else mean)
        return tot
    block += sum(sq(diagonal(s)) for s in NEUTRAL); lines = [l for l, k in LINE.items() if k == 0]; one = lambda l: {l: (0, 1)}
    lead = sum(sq(diagonal(one(l)) if l == m else ins(product(one(l), one(m)))) for l in lines for m in lines)
    kink = sum(sq(ins(product(one(l), one(m)))) for l in lines for m in KINKS)
    return q, block, lead, kink


# ---- 4. kernel bound of one charge sector ----------------------------------------------------------------------------------------------------------------

def walk(b, d, p):
    """E z(2 beta |g_1+...+g_d|)^p"""
    m = {1: [1]*(r.TERMS+1), 2: r.WALK[2], 3: r.WALK[3]}; x, y = b
    t = sum(up(raised(x, 2*k)*m[d][k]*m[p][k]*D, raised(y, 2*k)*r.fact(k)*r.fact(k+1)) for k in range(r.TERMS+1)); s, w = x*x*(d*p)**2, y*y; need(2*s < w*r.TERMS**2, "tail")
    return t+2*up(raised(s, r.TERMS+1)*D, raised(w, r.TERMS+1)*r.fact(r.TERMS+1)*r.fact(r.TERMS+2))


def sector(b, z_lo, dim_slice):
    """bound of the sum of kappa |s|^2 over the states of one charge vector, constant included; and over all states"""
    if dim_slice == 2:
        h = [D]+[walk(b, d, 2) for d in (1, 2)]; mean = up(h[2]+2*h[1]+h[0], 4); n = 8
    else:
        h = [D]+[times(x, r.cube_root(x)) for x in (walk(b, d, 3) for d in (1, 2, 3))]; mean = up(h[3]+3*h[2]+3*h[1]+h[0], 8); n = 24
    return r.over_power(mean, z_lo, n), r.over_power(h[-1], z_lo, n)


# ---- 5. flux weights and the box ----------------------------------------------------------------------------------------------------------------------------

def split(p, weight, number, kernel):
    """all pairs of states with energy >= 4 in which at least one has energy >= 6"""
    return min(2*times(p[6], weight, kernel), 2*number*times(p[10], weight)+times(p[6], weight, kernel))


def torus_2(cell, c1, c2, b):
    """2x2x2 torus"""
    S2 = s85.S2; p = [power(c1.u, n) for n in range(11)]; e2 = times(power(up(c2.z*D*D, c1.z_lo**2), 4), c2.four); free, whole = sector(b, c1.z_lo, 2); k = whole-D
    even, odd, pe, po, pair = s85.flat(cell); dbl = even+odd-D; q = 4*times(pe+po, pe+po)+2*times(pair, pair)+4*times(dbl, dbl); one = even+odd
    n0, n1, n2 = S2[0][1][1], S2[1][1][1], S2[2][1][1]
    w0 = times(even, even)+times(odd, odd)+2*times(p[4], q)+2*times(p[6], e2-D)+n0*times(p[8], e2)+split(p, e2, n0, min(k, free-D))
    w1 = 2*times(p[4], times(one+dbl, one+dbl)+times(pair, pair))+2*2*4*times(p[6], e2)+n1*times(p[8], e2)+split(p, e2, n1, min(k, free))
    return dict(w=(w0, w1, n2*times(p[8], e2)+split(p, e2, n2, min(k, free))), e2=e2, k=k, q=q, even=even, odd=odd, pe=pe, po=po)


def box(lo, hi):
    mult = lambda b, m: (m*b[0], b[1]); L1, L2, L4 = (Level(mult(lo, m), mult(hi, m)) for m in (1, 2, 4)); C1, C2 = r.Cell(lo, hi), r.Cell(mult(lo, 2), mult(hi, 2))
    s = torus_2(C1, L1, L2, hi); n1, p1, q1 = s["w"]; m1, m2, m3 = torus_2(C2, L2, L4, mult(hi, 2))["w"]; S3 = s85.S3
    M = times(power(up(L2.z*D*D, L1.z_lo**2), 24), m1+3*m2+4*m3); mean = n1+3*p1+4*q1; free, whole = sector(hi, L1.z_lo, 3); p = [power(L1.u, n) for n in range(11)]
    ins = Insert(Flat(L1, L2), s["k"]); q, block, lead, kink = low_states(ins, mean); k0, ke = min(whole, free)-D, min(whole-D, free)
    N0, N1, N2 = S3[0][1][1], S3[1][1][1], S3[2][1][1]; need(S3[3][1][0] == 0, "three charges need energy 6")
    x = times(n1, n1)+3*times(p1, p1)+4*times(q1, q1)-D+2*times(p[4], q)+2*times(p[6], M-D)+min(times(p[8], block), N0*times(p[8], M))+split(p, M, N0, k0)
    y1 = times(p[4], lead)+2*times(p[6], kink)+2*S3[1][0][1]*times(p[8], M)+N1*times(p[8], M)+split(p, M, N1, ke)
    y = x, y1, N2*times(p[8], M)+split(p, M, N2, ke), times(p[6], M, ke)
    plaq = next(f for f, n in PLAQ.items() if n == 0 and all(v[0] == 0 for v, _ in f)); half, pl = ({}, {}), ({plaq: (0, 1)}, {})
    norm = root2(times(*[ins.flat.content(half[h], pl[h], 0, 1) for h in (0, 1)])); rest = ins.neutral_rest(half, pl, 0, norm)
    a_lo = s85.lower_a(lo, hi); one, two = s85.free_weights(a_lo, s, mean, up(rest, 2)); top = s85.upper_box(y, one, two); cube, hyper_lo, ring, slab = s85.small_boxes(C1, a_lo, s)
    bottom = s85.down(*[hyper_lo]*256)*D//times(power(cube, 256), power(ring, 64), power(slab, 16), power(s85.torus3(s["w"]), 4))
    return y, up(times(top, top)*D, bottom), (q, block, lead, kink, k0)


PARTS = (((359, (835, 1000)), [2240, 2330, 2400, 2450, 2483, 2505, 2522, 2536, 2547, 2555, 2560]),
         ((408, (91, 100)), [2560, 2571, 2578, 2584, 2589, 2593, 2596, 2598, 2600]))


def main():
    print("STATES|slice=2x2x2|neutral=%d|lines_per_direction=4|kinked_loops_per_direction=%d|found_by=ENUMERATION" % (len(NEUTRAL), len(KINKS)))
    need([PARTS[0][1][0], PARTS[0][1][-1], PARTS[1][1][0], PARTS[1][1][-1]] == [2240, 2560, 2560, 2600], "cover")
    for (e, rate), edges in PARTS:
        limit = D+D*e//10000+D*e**2//(2*10**8)+D*e**3//(6*10**12); worst = 0; need(edges == sorted(edges), "cover")
        for lo, hi in zip(edges, edges[1:]):
            v = box((lo, 4000), (hi, 4000))[1]; need(v <= limit, "cell %d" % lo); worst = max(worst, v)
        print("CELLS|count=%d|cover=[%d/4000,%d/4000]|largest_exp(e2)-1_1e9<=%d|allowed_1e9=%d|rounds:rate=%d/%d,n=%d|PASS"
              % (len(edges)-1, edges[0], edges[-1], up((worst-D)*10**9, D), (limit-D)*10**9//D, rate[0], rate[1], s85.rounds(e, rate)))
    y, v, low = box((13, 20), (13, 20)); f = lambda t, m: up(t*m, D)
    print("POINT|beta=13/20|x_1e9=%d|y1_1e9=%d|y2_1e9=%d|y3_1e9=%d|exp(e2)-1_1e9<=%d" % (tuple(f(t, 10**9) for t in y)+(f(v-D, 10**9),)))
    print("LOW_STATES|beta=13/20|row_1e6=%d|block_1e6=%d|lines_1e6=%d|kinked_1e6=%d|kernel_one_charge_1e6=%d" % tuple(f(t, 10**6) for t in low))
    print("RESULT|e(2)<=359/10000 for 14/25<=beta<=16/25, e(2)<=408/10000 for 16/25<=beta<=13/20|PASS")


if __name__ == "__main__":
    main()
