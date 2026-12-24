#!/usr/bin/env python3
"""Separate reconstruction of project review 90 on the chain recon82, recon85, recon88 (no code shared with half82, reach85, reach88, reach90).
The torus (4,2,2) and its plaquettes are enumerated; the paths with one or more states other than the constant are summed one by one.
Integers only, units 1/D."""
import itertools

import recon82 as r
import recon85 as s85
import recon88 as t88
from recon82 import D, need, power, times, up
from recon85 import down
from recon88 import root2


# ---- plaquettes and cubes of a periodic box ------------------------------------------------------------------------------------------------

def plaquettes(sides):
    """{(i, j): number of plaquettes} and the number of unit cubes"""
    n = len(sides); sites = list(itertools.product(*[range(s) for s in sides])); step = lambda x, i: tuple((v+(k == i)) % sides[k] for k, v in enumerate(x)); seen = {}
    for x in sites:
        for i, j in itertools.combinations(range(n), 2):
            seen.setdefault((i, j), set()).add(frozenset([(x, i), (step(x, i), j), (step(x, j), i), (x, j)]))
    need(all(len(p) == 4 for v in seen.values() for p in v), "four links"); return {k: len(v) for k, v in seen.items()}, len(sites)*len(list(itertools.combinations(range(n), 3)))


P3, CUBES3 = plaquettes((4, 2, 2)); P4, CUBES4 = plaquettes((4, 4, 2, 2)); SHORT, LONG = P3[1, 2], P3[0, 1]+P3[0, 2]
need((SHORT, LONG, sum(P3.values()), CUBES3, CUBES4) == (16, 32, 48, 16, 256), "counts")


# ---- the new lower bound ----------------------------------------------------------------------------------------------------------------------

def insertions(a_lo, s, norm, a2):
    """lower bounds of |E F chi_1(p)| on (4,2,2), any centre twist"""
    mu, nu, mu_lo, nu_lo = s["even"]+s["odd"], s["pe"]+s["po"], D-s["odd"], 2*a_lo[1]-s["po"]; u = s["u"]; p = [power(u, n) for n in range(5)]
    spread = s["e2"]-down(mu_lo, mu_lo); need(spread >= 0 and nu_lo > 0, "spread")
    f = {(0, 0): mu, (0, 1): root2(times(p[4], spread)), (1, 1): root2(times(p[2], s["k"], s["e2"]))}; f[1, 0] = f[0, 1]
    g = {(0, 0): nu, (0, 1): root2(times(p[4], norm)), (1, 1): root2(times(p[2], s["k"], norm))}; g[1, 0] = g[0, 1]
    other = sum(times(g[w, x], f[x, y], f[y, z], f[z, w]) for w, x, y, z in itertools.product((0, 1), repeat=4) if w or x or y or z)
    short = down(nu_lo, mu_lo, mu_lo, mu_lo)-other
    large = up(D+3*a2, 2); need(large >= times(D+p[2], p[2]) and large >= 2*p[2], "changed kernel")
    charged = times(large, u, s["k"], s["e2"]); long = 2*down(a_lo[1], *[mu_lo]*4)-times(charged, f[1, 1], f[1, 1])
    need(short > 0 and long > 0, "insertions positive"); return short, long


def free_4422(a_lo, s, norm, a2):
    n0, n1, n2 = s["w"]; short, long = insertions(a_lo, s, norm, a2); u4 = down(*[a_lo[1]]*4)
    sectors = (n0+n1, n1+n2, n1+n2, n2+n2); whole = sum(times(x, x) for x in sectors)                      # charges of (4,2,2) with the long side as time
    slab = D+4*down(u4, 2*a_lo[1], 2*a_lo[1])*D//(s["even"]+s["odd"]); start = down(*[slab]*4)
    gain = down(u4, SHORT*down(short, short)+LONG*down(long, long))*D//whole
    return down(*[start+gain]*4)


def box(lo, hi):
    mult = lambda b, m: (m*b[0], b[1]); L1, L2 = (t88.Level(mult(lo, m), mult(hi, m)) for m in (1, 2)); c = r.Cell(lo, hi); y = t88.box(lo, hi)[0]
    s = t88.torus_2(c, L1, L2, hi); s["u"] = L1.u; n0, n1, n2 = s["w"]; flat = t88.Flat(L1, L2); ins = t88.Insert(flat, s["k"])
    face = next(f for f, n in t88.PLAQ.items() if n == 0 and all(x[0] == 0 for x, _ in f)); half, pl = ({}, {}), ({face: (0, 1)}, {})
    norms = [flat.content(half[h], pl[h], 0, 1) for h in (0, 1)]; rest = ins.neutral_rest(half, pl, 0, root2(times(*norms)))
    a_lo = s85.lower_a(lo, hi); one, old = s85.free_weights(a_lo, s, n0+3*n1+4*n2, up(rest, 2)); two = free_4422(a_lo, s, norms[0], L1.a[2]); need(two > old, "better than before")
    top = s85.upper_box(y, one, two); cube, hyper_lo, ring, slab = s85.small_boxes(c, a_lo, s)
    bottom = down(*[hyper_lo]*256)*D//times(power(cube, 256), power(ring, 64), power(slab, 16), power(s85.torus3(s["w"]), 4))
    return up(times(top, top)*D, bottom), old, two


PARTS = (((359, (835, 1000)), [2560, 2573, 2583, 2590, 2596, 2600]), ((408, (91, 100)), [2600, 2614, 2624, 2632, 2637, 2640]))


def main():
    print("TORUS|(4,2,2)|plaquettes=%d|with_long_side=%d|cubes=%d|(4,4,2,2)|cubes=%d|found_by=ENUMERATION" % (SHORT+LONG, LONG, CUBES3, CUBES4))
    need([PARTS[0][1][0], PARTS[0][1][-1], PARTS[1][1][0], PARTS[1][1][-1]] == [2560, 2600, 2600, 2640], "cover")
    for (e, rate), edges in PARTS:
        limit = D+D*e//10000+D*e**2//(2*10**8)+D*e**3//(6*10**12); worst = 0; need(edges == sorted(edges), "cover")
        for lo, hi in zip(edges, edges[1:]):
            v = box((lo, 4000), (hi, 4000))[0]; need(v <= limit, "cell %d" % lo); worst = max(worst, v)
        print("CELLS|count=%d|cover=[%d/4000,%d/4000]|largest_exp(e2)-1_1e9<=%d|allowed_1e9=%d|rounds:rate=%d/%d,n=%d|PASS"
              % (len(edges)-1, edges[0], edges[-1], up((worst-D)*10**9, D), (limit-D)*10**9//D, rate[0], rate[1], s85.rounds(e, rate)))
    v, old, two = box((33, 50), (33, 50)); print("POINT|beta=33/50|free4422-1_1e9>=%d|before=%d|exp(e2)-1_1e9<=%d" % ((two-D)*10**9//D, (old-D)*10**9//D, up((v-D)*10**9, D)))
    print("RESULT|e(2)<=359/10000 for 16/25<=beta<=13/20, e(2)<=408/10000 for 13/20<=beta<=33/50|PASS")


if __name__ == "__main__":
    main()
