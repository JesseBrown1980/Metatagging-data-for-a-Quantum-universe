#!/usr/bin/env python3
"""Separate reconstruction of project review 91 on the chain recon82, recon85, recon88, recon90 (no code shared with half82, reach85, reach88, reach90, reach91).
Done differently: the states of the partly open slices are found from their links; the moments of the weighted walks come from a recursion in one step
of the walk; the open tube is an explicit sum over closed paths of labels; the interval is covered by other cells. Integers only, units 1/D."""
import itertools

import recon82 as r
import recon85 as s85
import recon88 as t88
import recon90 as t90
from recon82 import D, binom, need, power, times, up
from recon85 import down
from recon88 import raised, root2

TERMS = r.TERMS


# ---- 1. the slice with some directions open ---------------------------------------------------------------------------------------------------

def present(curve, j):
    """no link of the curve wraps around one of the directions 0..j-1"""
    return not any(k < j and x[k] == 1 for x, k in curve)


STATES = [[s for s in t88.NEUTRAL if all(present(c, j) for c in s)] for j in range(4)]
FACES = [sum(present(f, j) for f in t88.PLAQ) for j in range(4)]
EDGES = [sum(present([l], j) for l in t88.LINKS) for j in range(4)]
SUP = [sum(t88.prod(t88.dim(t88.tensor(f, f)) for f in s.values()) for s in v) for v in STATES]


# ---- 2. walks with steps of length 1 and 2 ---------------------------------------------------------------------------------------------------

def moments(single, double):
    """E |sum of unit vectors and doubled unit vectors|^(2k): one more step w g changes |v|^2 to |v|^2 + w^2 + 2 w v.g, and E (v.g)^(2i) = cat_i (|v|/2)^(2i)"""
    m = [1]+[0]*TERMS
    for w in [1]*single+[2]*double:
        m = [sum(binom(k, 2*i)*(binom(2*i, i)//(i+1))*raised(w*w, i)*sum(binom(k-2*i, e)*raised(w*w, k-2*i-e)*m[i+e] for e in range(k-2*i+1)) for i in range(k//2+1)) for k in range(TERMS+1)]
    return m


THREE = moments(3, 0); WALKS = {(j, d): moments(j, d) for j in range(4) for d in range(4-j)}


def site(b, j, d):
    """E z(beta |walk|)^3"""
    x, y = b; m = WALKS[j, d]; tot = sum(up(raised(x, 2*k)*THREE[k]*m[k]*D, raised(2*y, 2*k)*r.fact(k)*r.fact(k+1)) for k in range(TERMS+1))
    s, w = 9*x*x*(j+2*d)**2, 4*y*y; need(2*s < w*TERMS*TERMS, "walk tail"); return tot+2*up(raised(s, TERMS+1)*D, raised(w, TERMS+1)*r.fact(TERMS+1)*r.fact(TERMS+2))


def kernel(b, z_lo, j):
    """neutral states of the slice with j open directions, constant excluded"""
    tot = sum(binom(3-j, d)*times(v, r.cube_root(v)) for d in range(4-j) for v in [site(b, j, d)])
    return r.over_power(up(tot, raised(2, 3-j)), z_lo, EDGES[j])-D


# ---- 3. open boxes -----------------------------------------------------------------------------------------------------------------------------

def tube(a, u, mul, top):
    """(2 open, 2 open, 2): closed paths of two labels; `top` labels, tail only for upper bounds"""
    link = lambda i, j: sum((k+1)*a[k] for k in range(len(a)) if s85.allowed(i, j, k))
    v = sum(mul(*[a[i]]*4, *[a[j]]*4, link(i, j), link(i, j)) for i in range(top) for j in range(top))
    return v+2*72*times(power(u, 4*top), sum((i+1)**2*power(a[i], 4) for i in range(top))+72*power(u, 4*top)) if u else v


def cube(a, u, n):
    """open cube with chi_n on one face, from above"""
    return s85.face(a[:9], n, times)+400*power(u, 29)


def flux_free(lo, hi, C, L1, L2, s, s2, w2, ins, mean):
    """1 + x for the 2x2x2x2 torus"""
    u = L1.u; p = [power(u, n) for n in range(11)]; a_lo = s85.lower_a(lo, hi); u4 = down(*[a_lo[1]]*4); front = up(L2.z*D*D, L1.z_lo**2); ratio = lambda n: power(front, n)
    c0, c1 = cube(L1.a, u, 0), cube(L1.a, u, 1); c0_lo, c1_lo = s85.face(a_lo, 0, down), s85.face(a_lo, 1, down); second3 = times(ratio(FACES[3]), cube(L2.a, L2.u, 0))
    hyper = times(c0, c0)+FACES[3]*times(p[4], c1, c1)+times(p[6], second3-down(c0_lo, c0_lo)-FACES[3]*down(c1_lo, c1_lo))
    cubes = down(u4, 2*a_lo[1], 2*a_lo[1]); below = [D+8*cubes, D+4*cubes, tube(a_lo[:6], 0, down, 3), c0_lo]
    one = s2["even"]+s2["odd"]; layer = times(one, one)+times(power(L2.u, 4), s2["q"])+times(power(L2.u, 6), s2["e2"]-D)
    second = [times(ratio(FACES[0]), w2[0]+3*w2[1]+4*w2[2]), times(ratio(FACES[1]), layer), times(ratio(FACES[2]), tube(L2.a[:14], L2.u, times, 6)), second3]
    sq = lambda v: times(v, v); pair = {}; diag = []
    for (i, a), (k, b) in itertools.combinations(enumerate(t88.NEUTRAL), 2):
        pair[i, k] = sq(ins(t88.product(a, b)))
    for a in t88.NEUTRAL:
        items = list(t88.product(a, a).items()); tot = 0
        for pick in itertools.product(*[[k for k, x in enumerate(f) if x] for _, f in items]):
            part = {l: tuple([0]*k+[1]) for (l, _), k in zip(items, pick) if k}; tot += t88.prod(f[k] for (_, f), k in zip(items, pick))*(ins(part) if part else mean)
        diag.append(sq(tot))
    total = 16*hyper; rest = []
    for j, weight in enumerate((1, 2, 4, 8)):
        ids = [i for i, a in enumerate(t88.NEUTRAL) if a in STATES[j]]; block = 2*sum(pair[e] for e in itertools.combinations(ids, 2))+sum(diag[i] for i in ids); k = kernel(hi, L1.z_lo, j)
        rest.append(times(p[8], block)+t88.split(p, second[j], SUP[j], k)); total += weight*(rest[-1]-down(below[j], below[j]))
    return total, rest


def box(lo, hi):
    mult = lambda b, m: (m*b[0], b[1]); L1, L2, L4 = (t88.Level(mult(lo, m), mult(hi, m)) for m in (1, 2, 4)); C1, C2 = r.Cell(lo, hi), r.Cell(mult(lo, 2), mult(hi, 2))
    y = t88.box(lo, hi)[0]; s = t88.torus_2(C1, L1, L2, hi); s2 = t88.torus_2(C2, L2, L4, mult(hi, 2)); s["u"] = L1.u; n0, n1, n2 = s["w"]; mean = n0+3*n1+4*n2
    flat = t88.Flat(L1, L2); ins = t88.Insert(flat, s["k"]); total, rest = flux_free(lo, hi, C1, L1, L2, s, s2, s2["w"], ins, mean); x = total-D; need(x < y[0], "better than before")
    face = next(f for f, n in t88.PLAQ.items() if n == 0 and all(v[0] == 0 for v, _ in f)); half, pl = ({}, {}), ({face: (0, 1)}, {})
    norms = [flat.content(half[i], pl[i], 0, 1) for i in (0, 1)]; gap = ins.neutral_rest(half, pl, 0, root2(times(*norms)))
    a_lo = s85.lower_a(lo, hi); one, _ = s85.free_weights(a_lo, s, mean, up(gap, 2)); two = t90.free_4422(a_lo, s, norms[0], L1.a[2])
    top = s85.upper_box((x,)+tuple(y[1:]), one, two); c, hyper_lo, ring, slab = s85.small_boxes(C1, a_lo, s)
    bottom = down(*[hyper_lo]*256)*D//times(power(c, 256), power(ring, 64), power(slab, 16), power(s85.torus3(s["w"]), 4))
    return up(times(top, top)*D, bottom), x, y[0], rest


PARTS = (((359, (835, 1000)), [5200, 5230, 5262, 5292, 5318, 5339, 5356, 5370, 5381, 5390, 5397, 5400]), ((408, (91, 100)), [5400, 5414, 5425, 5434, 5440]))


def main():
    print("SLICES|open_directions=0,1,2,3|states=%s|plaquettes=%s|links=%s|sup=%s|found_by=ENUMERATION" % tuple(",".join(str(v) for v in w) for w in ([len(s) for s in STATES], FACES, EDGES, SUP)))
    need([PARTS[0][1][0], PARTS[0][1][-1], PARTS[1][1][0], PARTS[1][1][-1]] == [5200, 5400, 5400, 5440], "cover")
    for (e, rate), edges in PARTS:
        limit = D+D*e//10000+D*e**2//(2*10**8)+D*e**3//(6*10**12); worst = 0; need(edges == sorted(edges), "cover")
        for lo, hi in zip(edges, edges[1:]):
            v = box((lo, 8000), (hi, 8000))[0]; need(v <= limit, "cell %d" % lo); worst = max(worst, v)
        print("CELLS|count=%d|cover=[%d/8000,%d/8000]|largest_exp(e2)-1_1e9<=%d|allowed_1e9=%d|rounds:rate=%d/%d,n=%d|PASS"
              % (len(edges)-1, edges[0], edges[-1], up((worst-D)*10**9, D), (limit-D)*10**9//D, rate[0], rate[1], s85.rounds(e, rate)))
    v, x, old, rest = box((17, 25), (17, 25)); f = lambda t: up(t*10**9, D)
    print("POINT|beta=17/25|x_1e9<=%d|before=%d|remainders_1e9<=%s|exp(e2)-1_1e9<=%d" % (f(x), f(old), ",".join(str(f(t)) for t in rest), f(v-D)))
    print("RESULT|e(2)<=359/10000 for 13/20<=beta<=27/40, e(2)<=408/10000 for 27/40<=beta<=17/25|PASS")


if __name__ == "__main__":
    main()
