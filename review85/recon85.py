#!/usr/bin/env python3
"""Separate reconstruction of the numbers of reach85.py: 4D SU(2), weight exp(beta sum 1/2 Tr U_p), 1/2 <= beta <= 57/100. Shares no code with it; the
elementary series and the twist-space step come from recon82.py, which shares no code with half82.py.

What is done differently:
  - the states of the 2x2 and 2x2x2 slices are enumerated per charge vector, and the sums of sup|s|^2 are derived from the link graphs, not typed in;
  - the doubling step is an average over centre twists, with the improved flux-free weight subtracted;
  - hypercube with all states chi_n of the six faces, ring as a sum over closed label sequences, slab with the half-difference for the odd flux;
  - the radii of the criterion are iterated with rounded roots;
  - the interval is covered by other cells.
Integers only, units 1/D, upper bounds unless a name ends in _lo."""
import itertools

import recon82 as r
from recon82 import D, need, up, times, power


def down(*v):
    x = D
    for y in v:
        x = x*y//D
    return x


# ---- 1. census per charge vector -----------------------------------------------------------------------------------------------------------

def graph_sup(labels, links):
    """joint supremum of sum |s|^2 over the states with these labels, energy 4: chi_2 of a line 9; one closed loop 4; two lines, apart or crossing, 16"""
    used = [l for n, l in zip(labels, links) if n]
    if 2 in labels:
        need(len(used) == 2 and set(used[0][:2]) == set(used[1][:2]), "double line"); return 9
    need(len(used) == 4, "four links"); deg = {}
    for l in used:
        for v in l[:2]:
            deg[v] = deg.get(v, 0)+1
    seen, todo = set(), [used[0][0]]
    while todo:
        v = todo.pop(); seen.add(v); todo += [w for l in used if v in l[:2] for w in l[:2] if w not in seen]
    return 4 if len(seen) == len(deg) == 4 and set(deg.values()) == {2} else 16


def census(d):
    """states with energy <= 4 on the torus 2^d: {(energy, charge vector): (number, sum of sup |s|^2)}"""
    n = 1 << d; links = [(x, x ^ 1 << k, k, x >> k & 1) for x in range(n) for k in range(d)]
    at = [[i for i, l in enumerate(links) if v in l[:2]] for v in range(n)]; out = {}

    def go(i, left, lab):
        if i == len(links):
            m = 1
            for v in range(n):
                m *= r.invariants([lab[j] for j in at[v] if lab[j]])
            if m:
                ch = [0]*d
                for a, l in zip(lab, links):
                    if l[3] == 0:
                        ch[l[2]] ^= a & 1
                e = 4-left; sup = {0: 1, 2: 4}.get(e) or graph_sup(lab, links); old = out.get((e, tuple(ch)), (0, 0)); out[e, tuple(ch)] = old[0]+m, old[1]+sup
            return
        for a in range(left+1):
            lab.append(a)
            if all(sum(lab[j] for j in at[v]) % 2 == 0 and 2*max(lab[j] for j in at[v]) <= sum(lab[j] for j in at[v]) for v in links[i][:2] if max(at[v]) == i):
                go(i+1, left-a, lab)
            lab.pop()
    go(0, 4, []); need(all(e % 2 == 0 for e, _ in out), "even energy"); table = {}
    for c in itertools.product((0, 1), repeat=d):                              # same numbers for all charge vectors of one weight
        v = out.get((2, c), (0, 0)), out.get((4, c), (0, 0)); need(table.setdefault(sum(c), v) == v, "symmetry")
    return table


S2, S3 = census(2), census(3)


# ---- 2. flux weights ---------------------------------------------------------------------------------------------------------------------------

def flat(c):
    """exact two-dimensional sums: even, odd, plaquette (even n, odd n), neighbouring lines, chi_2"""
    a = c.a; b = [up((n*a[n-1] if n else 0)+(n+2)*a[n+1], n+1) for n in range(11)]; t = 4*power(c.u, 40)
    return (sum(c.four[::2])+c.tail, sum(c.four[1::2])+c.tail, sum(times(power(a[n], 3), b[n]) for n in range(0, 11, 2))+t,
            sum(times(power(a[n], 3), b[n]) for n in range(1, 11, 2))+t, 2*sum(times(a[n], a[n], a[n+1], a[n+1]) for n in range(11))+c.tail)


def weights3(c1, c2, b):
    """2x2x2 torus: no flux, one plane, two or three planes; and data of the 2x2 slice"""
    u = c1.u; e2 = times(r.ratio(c2, c1, 4), sum(c2.four)+c2.tail); k = r.over_power(r.walk(b, 2), c1.z_lo, 8)-D
    even, odd, pe, po, pair = flat(c1); dbl = even+odd-D; one = even+odd; u4, u6, u8 = power(u, 4), power(u, 6), power(u, 8)
    lines, lines4 = S2[1][0][0], S2[1][1][1]; plaq = 4; pairs = 2; need((plaq+pairs+4, 4*plaq+16*pairs+9*4) == S2[0][1], "neutral states, 2x2")
    q = plaq*times(pe+po, pe+po)+pairs*times(pair, pair)+4*times(dbl, dbl); more = 2*times(u6, e2, k)
    none = times(even, even)+times(odd, odd)+2*times(u4, q)+2*times(u6, e2)+S2[0][1][1]*times(u8, e2)+more
    first = times(u4, lines*(times(one+dbl, one+dbl)+times(pair, pair)))+2*4*lines*times(u6, e2)+lines4*times(u8, e2)+more
    return dict(w=(none, first, S2[2][1][1]*times(u8, e2)+more), e2=e2, k=k, q=q, even=even, odd=odd, pe=pe, po=po, pair=pair, dbl=dbl)


def weights4(c1, c2, c4, b):
    """2x2x2x2 torus: x, y1, y2, y3; bound of E F; insertion remainder"""
    u = c1.u; s = weights3(c1, c2, b); n1, p1, q1 = s["w"]; n2, p2, q2 = weights3(c2, c4, (2*b[0], b[1]))["w"]
    M = times(r.ratio(c2, c1, 24), n2+3*p2+4*q2); w = r.walk(b, 3); k3 = r.over_power(times(w, r.cube_root(w)), c1.z_lo, 24)-D
    u4, u6, u8 = power(u, 4), power(u, 6), power(u, 8); rest = times(s["e2"], 2*u4+times(u, u, s["k"])); s4 = s["even"]+s["odd"]
    plaq, dbl, near = times(s4, s["pe"]+s["po"])+2*rest, times(s4, s["dbl"])+3*rest, times(s4, s["pair"])+4*rest; far = 4*times(u, u, s["e2"], 2*D+s["k"])
    lines = S3[1][0][0]; need((lines, S3[1][0][1]) == (4, 16) and (24+18+12, 24*4+18*16+12*9) == S3[0][1], "states, 2x2x2")
    q = 24*times(plaq, plaq)+12*times(near, near)+6*times(far, far)+12*times(dbl, dbl); more = 2*times(u6, M, k3); mean = n1+3*p1+4*q1
    x = times(n1, n1)+3*times(p1, p1)+4*times(q1, q1)-D+2*times(u4, q)+2*times(u6, M)+S3[0][1][1]*times(u8, M)+more
    y1 = times(u4, lines*times(mean+dbl, mean+dbl)+2*lines*times(near, near)+lines*times(far, far))+2*S3[1][0][1]*times(u6, M)+S3[1][1][1]*times(u8, M)+more
    return (x, y1, S3[2][1][1]*times(u8, M)+more, times(u6, M, k3)), s, mean, rest


def lower_a(lo, hi):
    """a_n from below on the cell"""
    p, q = lo; z = r.bessel(1, hi, True)
    return [D]+[p**n*r.bessel(n+1, lo, False)*D//((2*q)**n*r.fact(n+1)*z) for n in range(1, 9)]


def free_weights(a_lo, s, mean, rest):
    """lower bounds of the flux-free weights of the tori (4,2,2,2) and (4,4,2,2)"""
    u4, p2 = down(*[a_lo[1]]*4), down(2*a_lo[1], 2*a_lo[1]); p = down(2*a_lo[1]-s["po"], D-s["odd"])-2*rest; need(p > 0, "insertion positive")
    start = D+2*4*down(u4, p2); one = start+24*down(u4, p, p)*D//mean; two = D+4*down(u4, p2)*D//(s["even"]+s["odd"])
    return down(*[one]*4), down(*[two]*16)


# ---- 3. from sides 2 to sides 4, in twist space --------------------------------------------------------------------------------------------------

def doubled(U, d, planes, free):
    """flux weights after doubling side d; `free` is a lower bound of the new flux-free weight"""
    k = len(planes); full = 1 << k; mask = [sum(1 << i for i, p in enumerate(planes) if j in p) for j in range(max(map(max, planes))+1)]
    bs = [f for f in range(full) if not f & mask[d]]; N = {}

    def squared(e, zero):
        tw = [m for m in bs if not r.odd(m & zero)]
        return up(sum(sum((-1)**r.odd(b & m)*U[e | b] for b in bs)**2 for m in tw), D*len(tw))
    for e in range(full):
        if not e & ~mask[d]:
            top = squared(e, 0)
            for b in bs:
                N[e | b] = top if e or not b else squared(0, b)-free
    return {f: N[f] if any(f & m == f for m in mask) else min(N[f & m] for m in mask if f & m) for f in N}


def upper_box(y, one_free, two_free):
    """Z(2;4,4,4)"""
    PL, MASK = r.PL, r.MASK; U = {f: y[max(bin(f & m).count("1") for m in MASK)] if f else D+y[0] for f in range(64)}
    one = doubled(U, 1, PL, one_free); two = doubled(one, 2, PL, two_free); bit = lambda i, j: 1 << PL.index((i, j))
    S = [sum(r.squared(one, 2, e, [bit(0, 1)]) for e in (0, bit(0, 2), bit(1, 2), bit(0, 2) | bit(1, 2)))]
    S += [sum(two[e | b] for b in range(64) if not b & MASK[3]) for e in range(1, 64) if not e & ~MASK[3]]
    return sum(times(s, s) for s in S)


def torus3(w):
    """Z(4,4,4) in three dimensions"""
    PL = [(0, 1), (0, 2), (1, 2)]; U = {f: w[min(bin(f).count("1"), 2)] for f in range(8)}
    U = doubled(doubled(U, 0, PL, D), 1, PL, D)
    return sum(times(U[e]+U[e | 1], U[e]+U[e | 1]) for e in (0, 2, 4, 6))


# ---- 4. the small open boxes ------------------------------------------------------------------------------------------------------------------------

def allowed(i, j, k):
    return abs(i-j) <= k <= i+j and (i+j+k) % 2 == 0


def face(a, n, mul):
    """open cube with chi_n inserted on one face"""
    return sum((m+1)*mul(*[a[m]]*5, sum((k+1)*a[k] for k in range(len(a)) if allowed(m, n, k))) for m in range(6))


def small_boxes(c, a_lo, s):
    u = c.u; cube = face(c.a[:9], 0, times)+200*power(u, 36)
    hyper = down(*[face(a_lo, 0, down)]*2)+6*sum(down(*[a_lo[n]]*4, *[face(a_lo, n, down)]*2) for n in range(1, 4))
    top = 5; row = [sum((k+1)*c.a[k] for k in range(12) if allowed(i, j, k)) for i in range(top) for j in range(top)]; ring = 0
    for t in itertools.product(range(top), repeat=4):
        ring += times(*[c.four[i] for i in t], *[row[t[i]*top+t[(i+1) % 4]] for i in range(4)])
    whole = sum((i+1)**2*c.four[i] for i in range(top))+72*power(u, 20); ring += 4*72*times(power(u, 20), whole, whole, whole)
    rest = times(power(u, 6), s["e2"]-D); u4 = power(u, 4)
    plain = times(s["even"], s["even"])+times(s["odd"], s["odd"])+times(u4, s["q"])+rest
    sheet = 2*times(s["even"], s["odd"])+times(u4, s["q"])+up(rest, 2)
    return cube, hyper, ring, power(plain, 4)+power(sheet, 4)


def box(lo, hi):
    """(y, exp e(2)) for all couplings between lo and hi"""
    mult = lambda b, m: (m*b[0], b[1]); c1, c2, c4 = (r.Cell(mult(lo, m), mult(hi, m)) for m in (1, 2, 4)); a_lo = lower_a(lo, hi)
    y, s, mean, rest = weights4(c1, c2, c4, hi); free = free_weights(a_lo, s, mean, rest); top = upper_box(y, *free)
    cube, hyper_lo, ring, slab = small_boxes(c1, a_lo, s)
    bottom = down(*[hyper_lo]*256)*D//times(power(cube, 256), power(ring, 64), power(slab, 16), power(torus3(s["w"]), 4))
    return y, up(times(top, top)*D, bottom)


# ---- 5. radii of the criterion -------------------------------------------------------------------------------------------------------------------------

def root(x, n, upper):
    """n-th root of x/D"""
    t = x*D**(n-1); lo, hi = 0, 2*D
    need(t < hi**n, "root range")
    while hi-lo > 1:
        c = (lo+hi)//2
        if c**n <= t:
            lo = c
        else:
            hi = c
    return lo+1 if upper else lo


def radius(g):
    """least r with (1+r)^2/(1+r^2) >= g: r = c/(1+sqrt(1-c^2)), c = g-1"""
    c = g-D; need(0 <= c < D, "radius"); return up(c*D, D+root(D-times(c, c), 2, False))


def rounds(e, rate):
    """e(2) <= e/10000; every radius r_n <= rate^n, until 121 r_n <= rate^n; returns that n. exp(x) <= 1+x+x^2/2+x^3/5 for 0 <= x <= 1/4"""
    x = up(e*D, 10000); s = radius(D+x+up(times(x, x), 2)+up(times(x, x, x), 5)); n = 2; keep = down(*[up(rate[0]*D, rate[1])]*2)
    while True:
        need(s <= keep, "rate at n = %d" % n)
        if 121*s <= keep:
            return n
        for _ in range(3):
            need(4*s <= D, "radius above 1/4"); g = power(D+s, 2)
            g = times(g, power(root(D+s, n, True), 2)); t = down(s, s); low = down(t, root(t, n, False)); s = radius(up(g*D, D+low))
        s = times(s, root(s, n, True)); keep = keep*rate[0]//rate[1]; n += 1; need(n < 500, "no decay")


PARTS = (((359, (835, 1000)), [1000, 1030, 1052, 1068, 1081, 1091, 1099, 1106, 1112, 1116, 1120]),
         ((408, (91, 100)), [1120, 1124, 1128]+list(range(1130, 1137, 2))+[1137, 1138, 1139, 1140]))


def main():
    names = lambda t: ",".join("%d:%d/%d" % (k, v[1][0], v[1][1]) for k, v in sorted(t.items()))
    print("STATES|energy=4|charges:states/sum_sup2|slice=2x2|%s|slice=2x2x2|%s" % (names(S2), names(S3)))
    need(PARTS[0][1][0] == 1000 and PARTS[0][1][-1] == PARTS[1][1][0] and PARTS[1][1][-1] == 1140, "cover")
    for (e, rate), edges in PARTS:
        limit = D+D*e//10000+D*e**2//(2*10**8)+D*e**3//(6*10**12); worst = 0; need(edges == sorted(edges), "cover")
        for lo, hi in zip(edges, edges[1:]):
            v = box((lo, 2000), (hi, 2000))[1]; need(v <= limit, "cell %d" % lo); worst = max(worst, v)
        print("CELLS|count=%d|cover=[%d/2000,%d/2000]|largest_exp(e2)-1_1e9<=%d|allowed_1e9=%d|rounds:rate=%d/%d,n=%d|PASS"
              % (len(edges)-1, edges[0], edges[-1], up((worst-D)*10**9, D), (limit-D)*10**9//D, rate[0], rate[1], rounds(e, rate)))
    y, v = box((57, 100), (57, 100))
    print("POINT|beta=57/100|x_1e9=%d|y1_1e9=%d|y2_1e9=%d|y3_1e9=%d|exp(e2)-1_1e9<=%d" % (tuple(up(s*10**9, D) for s in y)+(up((v-D)*10**9, D),)))
    print("RESULT|e(2)<=359/10000 for 1/2<=beta<=14/25, e(2)<=408/10000 for 14/25<=beta<=57/100|PASS")


if __name__ == "__main__":
    main()
