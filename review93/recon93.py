#!/usr/bin/env python3
"""Separate reconstruction of project review 93 on the chain recon82, recon85, recon88, recon90, recon91 (no code shared with the reach programs).
Done differently: the states of energy 6 come from the cycle space of the link graph, their suprema from the number of independent cycles, and their number is
compared with the state counter of recon82.py; the two-dimensional means are taken region by region; the traces of the 2x2 slice are summed charge by charge; the
interval is covered by other cells. Integers only, units 1/D."""
import itertools

import recon82 as r
import recon85 as s85
import recon88 as t88
import recon90 as t90
import recon91 as t91
from recon82 import D, need, power, times, up
from recon85 import down
from recon88 import raised, root2

ONE, X1, X2 = (1,), (0, 1), (0, 0, 1); SQ = t88.tensor(X1, X1); four = lambda f: t88.tensor(f, f)


# ---- 1. states of energy 6 ----------------------------------------------------------------------------------------------------------------------

def even_sets():
    """all sets of links with an even number at every site, as sums of a basis of the cycle space"""
    tree, root = [], {x: x for x in t88.SITES}; index = {l: 1 << i for i, l in enumerate(t88.LINKS)}; path = {t88.SITES[0]: 0}

    def find(x):
        while root[x] != x:
            x = root[x]
        return x
    for l in t88.LINKS:
        a, b = find(l[0]), find(t88.step(*l))
        if a != b:
            root[a] = b; tree.append(l)
    while len(path) < 8:
        for l in tree:
            a, b = l[0], t88.step(*l)
            for u, v in ((a, b), (b, a)):
                if u in path and v not in path:
                    path[v] = path[u] ^ index[l]
    out = {0}
    for l in t88.LINKS:
        if l not in tree:
            c = path[l[0]] ^ path[t88.step(*l)] ^ index[l]; out |= {x ^ c for x in out}
    need(len(out) == 1 << 17, "cycle space"); return {n: [frozenset(l for l in t88.LINKS if index[l] & x) for x in out if x.bit_count() == n] for n in (2, 4, 6)}


def pieces(links):
    """connected components as sets of sites"""
    comp = []
    for l in links:
        ends = {l[0], t88.step(*l)}; near = [c for c in comp if c & ends]; comp = [c for c in comp if not c & ends]+[ends.union(*near)]
    return comp


def cycles(links):
    comp = pieces(links); return len(links)-sum(len(c) for c in comp)+len(comp)


def odd(labels):
    return tuple(sum(m for (x, k), m in labels.items() if k == j and x[j] == 0) % 2 for j in range(3))


SETS = even_sets()


def energy6(j=0):
    """{charge: {(number of labels 1, 2, 3): [number of sets, joint supremum of all |s|^2]}}; the supremum of a line and a disjoint kinked loop is kept as 4 chi_1(line)^2"""
    out = {}

    def add(labels, name, sup):
        if t91.present(labels, j):
            e = out.setdefault(odd(labels), {}).setdefault(name, [0, 0]); e[0] += 1; e[1] += sup
    for c in SETS[6]:
        n = cycles(c); add({l: 1 for l in c}, "line+loop" if odd({l: 1 for l in c}) == (0, 0, 0) and n == 2 else "ones", 4**n)
    for c in SETS[4]:
        comp = pieces(c)
        for l in t88.LINKS:
            a, b = ([i for i, v in enumerate(comp) if x in v] for x in (l[0], t88.step(*l)))
            if l not in c and a and b:
                need(all(sum(x in (m[0], t88.step(*m)) for m in c) == 2 for x in (l[0], t88.step(*l))), "ends of the double link")
                add({**{m: 1 for m in c}, l: 2}, "theta" if a == b else "bridge", 12 if a == b else 1)
    for l, m in itertools.permutations(t88.LINE, 2):
        add({**{v: 2 for v in l}, **{v: 1 for v in m}}, "2211", 36)
    for l in t88.LINE:
        add({v: 3 for v in l}, "33", 16)
    return out


def compare():
    """the number of independent states against the state counter of recon82.py"""
    known = {k: v for k, v in r.states(6).items() if k[0] == 6}; mine = {}
    names = {"ones": (1,)*6, "line+loop": (1,)*6, "theta": (1, 1, 1, 1, 2), "bridge": (1, 1, 1, 1, 2), "2211": (1, 1, 2, 2), "33": (3, 3)}

    def count(labels):
        n = 1
        for x in t88.SITES:
            n *= r.invariants([m for (y, k), m in labels.items() if x in (y, t88.step(y, k))])
        return n
    for q, e in energy6().items():
        for name, (n, _) in e.items():
            if name in ("theta", "bridge", "33"):
                key = (6, sum(q), names[name]); mine[key] = mine.get(key, 0)+n
    for c in SETS[6]:
        key = (6, sum(odd({l: 1 for l in c})), names["ones"]); mine[key] = mine.get(key, 0)+count({l: 1 for l in c})
    for l, m in itertools.permutations(t88.LINE, 2):
        lab = {**{v: 2 for v in l}, **{v: 1 for v in m}}; key = (6, sum(odd(lab)), names["2211"]); mine[key] = mine.get(key, 0)+count(lab)
    need(mine == known, "the lists of states of energy 6 agree"); return sum(known.values())


# ---- 2. means with the weight F^2 ------------------------------------------------------------------------------------------------------------------

class Mean2:
    def __init__(self, b, L2, L4):
        """b: upper end of 2 beta"""
        self.flat = t88.Flat(L2, L4); self.flat.normal = 2; self.p = [power(L2.u, n) for n in range(9)]; self.a, self.c = L2.a, L4.a; self.front = self.flat.front[1]
        layer = lambda c: all(x[2] == 0 for x, _ in c); self.rows = [[l for l, k in t88.LINE.items() if k == d and layer(l)] for d in (0, 1)]
        self.free = t88.sector(b, L2.z_lo, 2)[0]; self.kink = next(c for c in t88.KINKS if layer(c)); self.face = next(f for f, n in t88.PLAQ.items() if n == 2 and layer(f))
        n = t88.LABELS; tail = lambda u, e: 4*n*n*power(u, e*n); self.sigma = [D+sum((m+1)**2*power(a[m], 4) for m in range(1, n))+tail(a[1], 4) for a in (self.a, self.c)]
        self.sigma[1] = times(self.sigma[1], self.front); self.strip = sum((m+1)**2*power(self.a[m], 2) for m in range(1, n))+tail(self.a[1], 2); self.unit = self.trace({}, {})

    def m(self, curves, plaq, square=0):
        return self.flat.mean(curves, plaq, square)

    def trace(self, curves, plaq):
        """bound of Tr (G g K)^2, g >= 0 of mean 1 given by class functions of one curve or one plaquette"""
        p = self.p; g = next(iter(list(curves.values())+list(plaq.values())), ONE); second = t88.tensor(g, g)[0]; m = self.m
        mean, norm = m(curves, plaq), m({c: four(f) for c, f in curves.items()}, {c: four(f) for c, f in plaq.items()}, 1)
        # no charge: constant with constant, constant with energy >= 4, energy >= 4 with energy >= 4
        total = times(mean, mean)+2*times(p[4], norm)+times(norm, (4*4+2*16)*p[8]+4*9*power(self.a[2], 4)+times(p[6], self.free-D))
        for d in (0, 1):                                                      # charge along d
            l, k = self.rows[d]; with_ = lambda c, f: {**curves, c: t88.tensor(curves.get(c, ONE), f)}
            if not curves or next(iter(curves)) in (l, k):
                one = [m(with_(c, SQ), plaq) for c in (l, k)]; both = with_(l, X1); both[k] = t88.tensor(both.get(k, ONE), X1); off = m(both, plaq)
                sides = [m({c: four(f) for c, f in with_(e, X1).items()}, {c: four(f) for c, f in plaq.items()}, 1) for e in (l, k)]
            else:                                                             # the line crosses: one disk, or two strips
                one = [self.sigma[0]]*2; off = m({l: X1, k: X1}, {})+times(self.strip, self.strip, root2((second-1)*D)); sides = [second*self.sigma[1]]*2
            total += times(p[4], sum(times(v, v) for v in one)+2*times(off, off))+2*times(p[6], sum(sides))+times(norm, 4*4*p[8]+times(p[6], self.free))
        return total+times(norm, (4*4+4*16)*p[8]+times(p[6], self.free))      # both charges

    def rough(self, e2, e4):
        """the same for any curves that leave a disk or an annulus, from E g^2 and E g^4"""
        p = self.p; (a, b), (c, d) = e2, e4; norm = up(self.sigma[1]*a, b); g2 = up(self.sigma[0]*a, b); l, k = self.rows[0]; pair = self.m({l: SQ, k: SQ}, {}); quart = 2*self.sigma[0]
        side = min(4*norm, root2(times(up(self.sigma[1]*c, d), 2*self.sigma[1]))); one_way = times(p[4], 2*times(g2, quart)+2*times(g2, pair))+2*times(p[6], 2*side)+times(norm, 16*p[8]+times(p[6], self.free))
        return times(self.sigma[0], self.sigma[0])+times(norm, 2*p[4]+48*p[8]+36*power(self.a[2], 4)+times(p[6], self.free-D)+80*p[8]+times(p[6], self.free))+2*one_way


def box(lo, hi, counts):
    mult = lambda b, m: (m*b[0], b[1]); L1, L2, L4 = (t88.Level(mult(lo, m), mult(hi, m)) for m in (1, 2, 4)); C1, C2 = r.Cell(lo, hi), r.Cell(mult(lo, 2), mult(hi, 2))
    y_old, _, low = t88.box(lo, hi); lead, kink, k0 = low[2:]; s = t88.torus_2(C1, L1, L2, hi); s2 = t88.torus_2(C2, L2, L4, mult(hi, 2)); s["u"] = L1.u; n0, n1, n2 = s["w"]; mean = n0+3*n1+4*n2
    flat = t88.Flat(L1, L2); ins = t88.Insert(flat, s["k"]); total, before = t91.flux_free(lo, hi, C1, L1, L2, s, s2, s2["w"], ins, mean); a_lo = s85.lower_a(lo, hi)
    p = [power(L1.u, n) for n in range(13)]; f1 = up(L2.z*D*D, L1.z_lo**2); heavy = min(D, up(power(L1.a[2], 2)*D, down(*[a_lo[1]]*4))); triple = power(up(L1.a[3]*D, down(*[a_lo[1]]*3)), 4)
    q = Mean2(mult(hi, 2), L2, L4); root = lambda t: root2(times(t, q.unit)); row = q.rows[0][0]; line = q.trace({row: SQ}, {}); face = root(q.trace({}, {q.face: SQ})); double = root(q.trace({row: four(X2)}, {}))
    loop = root(q.rough((2, 1), (14, 1))); single = root(line); cross = root(q.rough((4, 1), (196, 1)))+root(q.rough((20, 9), (22, 1)))
    # weights of the 54 states, matrix elements as in recon88, now with the eigenvalue of a line in the label 2
    sq = lambda v: times(v, v); is_double = [any(f == X2 for f in a.values()) for a in t88.NEUTRAL]; w = [heavy if d else D for d in is_double]; pair = {}
    for (i, a), (k, b) in itertools.combinations(enumerate(t88.NEUTRAL), 2):
        pair[i, k] = times(w[i], w[k], sq(ins(t88.product(a, b))))

    def diagonal(a):
        items = list(t88.product(a, a).items()); tot = 0
        for pick in itertools.product(*[[k for k, x in enumerate(f) if x] for _, f in items]):
            part = {l: tuple([0]*k+[1]) for (l, _), k in zip(items, pick) if k}; tot += t88.prod(f[k] for (_, f), k in zip(items, pick))*(ins(part) if part else mean)
        return tot
    diag = [times(w[i], w[i], sq(diagonal(a))) for i, a in enumerate(t88.NEUTRAL)]
    one = s2["even"]+s2["odd"]; layer = times(one, one)+times(power(L2.u, 4), s2["q"])+times(power(L2.u, 6), s2["e2"]-D); w2 = s2["w"]
    second = [times(power(f1, 24), min(w2[0]+3*w2[1]+4*w2[2], q.unit)), times(power(f1, 16), layer), times(power(f1, 10), t91.tube(L2.a[:14], L2.u, times, 6)), times(power(f1, 6), t91.cube(L2.a, L2.u, 0))]
    x = total-D; rest = []
    for j, weight in enumerate((1, 2, 4, 8)):
        ids = [i for i, a in enumerate(t88.NEUTRAL) if a in t91.STATES[j]]; block = 2*sum(pair[e] for e in itertools.combinations(ids, 2))+sum(diag[i] for i in ids); front = power(f1, t91.FACES[j])
        mean_sum = sum(times(heavy, double) if is_double[i] else face if len(a) == 1 else line for i, a in ((i, t88.NEUTRAL[i]) for i in ids)); e6 = counts[j].get((0, 0, 0), {}); sup = lambda n: e6.get(n, (0, 0))
        six = times(second[j], sup("ones")[1]*D+sup("theta")[1]*heavy+up(16*sup("bridge")[0]*heavy, 3))+4*sup("line+loop")[0]*times(front, single)
        new = times(p[8], block)+2*times(p[10], front, mean_sum)+times(p[12], six)+times(p[8], second[j], t91.kernel(hi, L1.z_lo, j)); x += weight*(new-before[j]); rest.append(new)
    m0, f0 = second[0], power(f1, 24); far = times(p[8], m0, D+k0); charged = []
    for c in ((1, 0, 0), (1, 1, 0), (1, 1, 1)):
        e = counts[0][c]; v = lambda n: e.get(n, (0, 0)); weights = {"ones": D, "theta": heavy, "2211": times(heavy, heavy), "33": triple}; need(not v("line+loop")[0], "names")
        charged.append(times(m0, p[12], sum(v(n)[1]*g for n, g in weights.items())+up(16*v("bridge")[0]*heavy, 3))+far)
    y1 = times(p[4], lead)+2*times(p[6], kink)+times(p[8], f0, 2*4*single+len(t88.KINKS)*loop)+charged[0]; y2 = times(p[8], f0, 8*line+8*loop+8*cross)+charged[1]
    y = (x, min(y1, y_old[1]), min(y2, y_old[2]), min(charged[2], y_old[3]))
    fc = next(f for f, n in t88.PLAQ.items() if n == 0 and all(v[0] == 0 for v, _ in f)); half, pl = ({}, {}), ({fc: (0, 1)}, {}); norms = [flat.content(half[i], pl[i], 0, 1) for i in (0, 1)]
    gap = ins.neutral_rest(half, pl, 0, root2(times(*norms))); lower1, _ = s85.free_weights(a_lo, s, mean, up(gap, 2)); lower2 = t90.free_4422(a_lo, s, norms[0], L1.a[2])
    top = s85.upper_box(y, lower1, lower2); c, hyper_lo, ring, slab = s85.small_boxes(C1, a_lo, s)
    bottom = down(*[hyper_lo]*256)*D//times(power(c, 256), power(ring, 64), power(slab, 16), power(s85.torus3(s["w"]), 4))
    return up(times(top, top)*D, bottom), y, rest, q.unit


PARTS = (((359, (835, 1000)), [13600, 13713, 13814, 13904, 13985, 14057, 14122, 14180, 14231, 14276, 14316, 14352, 14384, 14413, 14439, 14462, 14482, 14500, 14515, 14528, 14539,
                              14548, 14556, 14565, 14573, 14579, 14586, 14592, 14596, 14600]),
         ((408, (91, 100)), [14600, 14620, 14638, 14653, 14666, 14677, 14686, 14697, 14706, 14714, 14720, 14727, 14733, 14738, 14742, 14745, 14748, 14750]))


def main():
    counts = [energy6(j) for j in range(4)]; total = compare(); show = lambda e: ",".join("%s:%d/%d" % (k, *v) for k, v in sorted(e.items()))
    print("ENERGY6|states=%d|agree_with=recon82|neutral=%s|open1=%s|open2=%s|open3=%s" % ((total,)+tuple(show(c[0, 0, 0]) for c in counts)))
    print("ENERGY6|one_charge=%s|two_charges=%s|three_charges=%s" % tuple(show(counts[0][c]) for c in ((1, 0, 0), (1, 1, 0), (1, 1, 1))))
    need([PARTS[0][1][0], PARTS[0][1][-1], PARTS[1][1][0], PARTS[1][1][-1]] == [13600, 14600, 14600, 14750], "cover")
    for (e, rate), edges in PARTS:
        limit = D+D*e//10000+D*e**2//(2*10**8)+D*e**3//(6*10**12); worst = 0; need(edges == sorted(set(edges)), "cover")
        for lo, hi in zip(edges, edges[1:]):
            v = box((lo, 20000), (hi, 20000), counts)[0]; need(v <= limit, "cell %d" % lo); worst = max(worst, v)
        print("CELLS|count=%d|cover=[%d/20000,%d/20000]|largest_exp(e2)-1_1e9<=%d|allowed_1e9=%d|rounds:rate=%d/%d,n=%d|PASS"
              % (len(edges)-1, edges[0], edges[-1], up((worst-D)*10**9, D), (limit-D)*10**9//D, rate[0], rate[1], s85.rounds(e, rate)))
    v, y, rest, unit = box((59, 80), (59, 80), counts); f = lambda t: up(t*10**9, D)
    print("POINT|beta=59/80|x,y1,y2,y3_1e9<=%s|remainders_1e9<=%s|unit_1e9<=%d|exp(e2)-1_1e9<=%d" % (",".join(str(f(t)) for t in y), ",".join(str(f(t)) for t in rest), f(unit), f(v-D)))
    print("RESULT|e(2)<=359/10000 for 17/25<=beta<=73/100, e(2)<=408/10000 for 73/100<=beta<=59/80|PASS")


if __name__ == "__main__":
    main()
