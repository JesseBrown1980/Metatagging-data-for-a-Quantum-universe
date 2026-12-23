#!/usr/bin/env python3
"""Separate reconstruction of the box number of half82.py: 4D SU(2), weight exp(beta sum 1/2 Tr U_p), 0 < beta <= 1/2. Shares no code with it.

What is done differently:
  - the lowest gauge-invariant states of the 2x2x2 slice are enumerated here instead of being quoted (two links between neighbours are kept apart);
  - the averages over random walks of unit quaternions come from |G+g|^2 = |G|^2 + 1 + 2|G|cos with Catalan moments of the cosine;
  - the doubling step is evaluated as an average over centre twists instead of a sum over cosets;
  - the interval (0, 1/2] is covered by other cells.
Integers only. Every number is an upper bound in units of 1/D unless its name ends in _lo. A coupling is a pair (numerator, denominator)."""
import itertools

D = 10**40
TERMS = 40


def need(ok, label):
    if not ok:
        raise ArithmeticError(label)


def up(a, b):
    return -(-a//b)


def times(*v):
    r = D
    for x in v:
        r = up(r*x, D)
    return r


def power(x, n):
    return times(*[x]*n)


def binom(n, k):
    r = 1
    for i in range(k):
        r = r*(n-i)//(i+1)
    return r


def fact(n):
    r = 1
    for i in range(2, n+1):
        r *= i
    return r


# ---- 1. states of the 2x2x2 slice -------------------------------------------------------------------------------------------------

def invariants(labels):
    """multiplicity of the trivial representation in a product of SU(2) representations of dimensions n+1"""
    c = {0: 1}
    for n in labels:
        e = {}
        for a, m in c.items():
            for b in range(abs(a-n), a+n+1, 2):
                e[b] = e.get(b, 0)+m
        c = e
    return c.get(0, 0)


def states(top):
    """number of gauge-invariant states by (energy, number of odd charges, sorted labels)"""
    links = [(x, x ^ 1 << k, k, x >> k & 1) for x in range(8) for k in range(3)]
    at = [[i for i, l in enumerate(links) if v in l[:2]] for v in range(8)]; count = {}

    def closed(v, lab):
        t = [lab[j] for j in at[v]]
        return sum(t) % 2 == 0 and 2*max(t) <= sum(t)

    def go(i, left, lab):
        if i == 24:
            m = 1
            for v in range(8):
                m *= invariants([lab[j] for j in at[v] if lab[j]])
            if m:
                ch = [0]*3
                for n, l in zip(lab, links):
                    if l[3] == 0:
                        ch[l[2]] ^= n & 1
                key = (top-left, sum(ch), tuple(sorted(n for n in lab if n))); count[key] = count.get(key, 0)+m
            return
        for n in range(left+1):
            lab.append(n)
            if all(closed(v, lab) for v in links[i][:2] if max(at[v]) == i):
                go(i+1, left-n, lab)
            lab.pop()
    go(0, top, [])
    return count


def census():
    c = states(5); total = {}
    for (e, ch, _), m in c.items():
        total[e, ch] = total.get((e, ch), 0)+m
    need(total == {(0, 0): 1, (2, 1): 12, (4, 0): 54, (4, 1): 48, (4, 2): 96}, "states")
    single, doubled = c[4, 0, (1, 1, 1, 1)], c[4, 0, (2, 2)]
    lines = total[2, 1]//3; pairs = 3*binom(lines, 2)
    print("STATES|slice=2x2x2|energy<=5|vacuum=1|E2_one_charge=12|E4_neutral=54|E4_one_charge=48|E4_two_charges=96|odd_energies=0")
    return {"lines": lines, "pairs": pairs, "plaquettes": single-pairs, "double": doubled}


# ---- 2. one coupling interval ---------------------------------------------------------------------------------------------------------

def bessel(m, b, upper):
    """enclosure of m! I_m(b) (2/b)^m = sum_k (b^2/4)^k m!/(k!(k+m)!)"""
    p, q = b; x, y = p*p, 4*q*q; t = s = D; k = 0
    while t > 1:
        k += 1; t = up(t*x, y*k*(k+m)); s += t
    return s+2*t if upper else s-2*k-2


class Cell:
    """bounds for every coupling between lo and hi"""
    def __init__(self, lo, hi):
        p, q = hi; self.z, self.z_lo = bessel(1, hi, True), bessel(1, lo, False)
        self.a = [D]+[up(up(p**n*bessel(n+1, hi, True), (2*q)**n*fact(n+1))*D, self.z_lo) for n in range(1, 12)]
        self.u = self.a[1]; low = bessel(2, lo, False)*D//(4*bessel(1, hi, True))      # u/beta >= low/D
        need(all(D**n <= 2**n*fact(n+1)*low**n for n in range(2, 12)) and 26*low >= D, "a_n <= u^n")
        need(2*self.u <= D, "u <= 1/2"); self.tail = 3*power(self.u, 44)
        self.four = [power(x, 4) for x in self.a]


def walk_moments(d):
    """E |g_1+...+g_d|^(2k), exact integers"""
    cat = [binom(2*j, j)//(j+1) for j in range(TERMS+1)]; m = [1]*(TERMS+1)
    for _ in range(d-1):
        m = [sum(binom(k, 2*j)*cat[j]*sum(binom(k-2*j, i)*m[j+i] for i in range(k-2*j+1)) for j in range(k//2+1)) for k in range(TERMS+1)]
    return m


WALK = {d: walk_moments(d) for d in (2, 3)}


def walk(b, d):
    """E z(2b|G_d|)^d with z(r) = 2 I_1(r)/r; the coefficients of z^d are again the moments of the walk"""
    p, q = b; s = sum(up(p**(2*k)*WALK[d][k]**2*D, q**(2*k)*fact(k)*fact(k+1)) for k in range(TERMS+1))
    r, w = p*p*d**4, q*q; need(2*r < w*TERMS*TERMS, "tail")
    return s+2*up(r**(TERMS+1)*D, w**(TERMS+1)*fact(TERMS+1)*fact(TERMS+2))


def cube_root(x):
    lo, hi = 0, 16*D
    while hi-lo > 1:
        c = (lo+hi)//2
        if c**3 >= x*D*D:
            hi = c
        else:
            lo = c
    return hi


def ratio(c2, c1, n):
    """(z(2b)/z(b)^2)^n"""
    return power(up(c2.z*D*D, c1.z_lo**2), n)


def over_power(x, z_lo, n):
    for _ in range(n):
        x = up(x*D, z_lo)
    return x


def small_torus(c1, c2, b):
    """flux weights of the 2x2x2 torus: none, one plane, two or three planes; also E F2^2, its kernel bound, E F2"""
    u = c1.u; e2 = times(ratio(c2, c1, 4), sum(c2.four)+c2.tail); k = over_power(walk(b, 2), c1.z_lo, 8)-D
    even, odd = sum(c1.four[::2])+c1.tail, sum(c1.four[1::2])+c1.tail
    none = times(even, even)+times(odd, odd)+2*times(power(u, 4), e2-D)+times(power(u, 4), e2, k)
    return none, times(u, u, e2, k), times(power(u, 4), e2, k), e2, k, sum(c1.four)+c1.tail


def torus(lo, hi, N):
    """bounds x, y1, y2, y3 for the flux weights of the 2x2x2x2 torus"""
    mult = lambda b, m: (m*b[0], b[1])
    c1, c2, c4 = Cell(lo, hi), Cell(mult(lo, 2), mult(hi, 2)), Cell(mult(lo, 4), mult(hi, 4)); a, u = c1.a, c1.u
    n1, p1, q1, e2, k2, s4 = small_torus(c1, c2, hi); n2, p2, q2, _, _, _ = small_torus(c2, c4, mult(hi, 2))
    M = times(ratio(c2, c1, 24), n2+3*p2+4*q2); w = walk(hi, 3); k3 = over_power(times(w, cube_root(w)), c1.z_lo, 24)-D
    rest = times(e2, 2*power(u, 4)+times(u, u, k2))

    def insertion(flat, sup):
        return times(s4, flat)+sup*rest
    chi = [up((n*a[n-1] if n else 0)+(n+2)*a[n+1], n+1) for n in range(11)]
    plaq = insertion(sum(times(power(a[n], 3), chi[n]) for n in range(11))+4*power(u, 43), 2)
    dbl = insertion(s4-D, 3); near = insertion(2*sum(times(a[n], a[n], a[n+1], a[n+1]) for n in range(11))+c1.tail, 4)
    far = 4*times(u, u, e2, 2*D+k2)
    near_pairs, far_pairs = 2*N["pairs"]//3, N["pairs"]//3; need(near_pairs+far_pairs == N["pairs"], "pairs")
    sup = 4*N["plaquettes"]+16*N["pairs"]+9*N["double"]
    q = N["plaquettes"]*times(plaq, plaq)+near_pairs*times(near, near)+far_pairs*times(far, far)+N["double"]*times(dbl, dbl)
    x = times(n1, n1)+3*times(p1, p1)+4*times(q1, q1)-D+2*times(power(u, 4), q)+2*times(power(u, 6), M)
    x += times(M, sup*power(u, 8)+2*times(power(u, 6), k3))
    diag = n1+3*p1+4*q1+dbl; L = N["lines"]; y2 = times(power(u, 4), M, k3)
    y1 = times(power(u, 4), L*times(diag, diag)+2*L*times(near, near)+L*times(far, far))+2*4*L*times(power(u, 6), M)+y2
    return x, y1, y2, times(power(u, 6), M, k3)


# ---- 3. from sides 2 to the box, in twist space ---------------------------------------------------------------------------------------------

PL = list(itertools.combinations(range(4), 2))
MASK = [sum(1 << i for i, p in enumerate(PL) if k in p) for k in range(4)]


def odd(x):
    return bin(x).count("1") & 1


def squared(U, d, e, zero):
    """bound of the sum of N[e,b] over the span of `zero`: mean over the slice twists that vanish on it of the squared trace"""
    bs = [f for f in range(64) if not f & MASK[d]]; tw = [m for m in bs if not any(odd(m & z) for z in zero)]
    return up(sum(sum((-1)**odd(b & m)*U[e | b] for b in bs)**2 for m in tw), D*len(tw))


def doubled(U, d):
    N = {}
    for e in range(64):
        if not e & ~MASK[d]:
            flat = squared(U, d, e, [])
            for b in range(64):
                if not b & MASK[d]:
                    N[e | b] = flat if e or not b else squared(U, d, 0, [b])-D
    return {f: N[f] if any(f & m == f for m in MASK) else min(N[f & m] for m in MASK if f & m) for f in N}


def box(x, y1, y2, y3):
    """bound of exp(e(2)) = Z(2;4,4,4)^2/Z(4;4,4,4)"""
    y = [None, y1, y2, y3]; U = {f: y[max(bin(f & m).count("1") for m in MASK)] if f else D+x for f in range(64)}
    one = doubled(U, 1); two = doubled(one, 2); bit = lambda i, j: 1 << PL.index((i, j))
    S = [sum(squared(one, 2, e, [bit(0, 1)]) for e in (0, bit(0, 2), bit(1, 2), bit(0, 2) | bit(1, 2)))]
    S += [sum(two[e | b] for b in range(64) if not b & MASK[3]) for e in range(1, 64) if not e & ~MASK[3]]
    total = sum(times(s, s) for s in S)
    return times(total, total)


def main():
    N = census()
    # exp(359/10000) from below
    limit = D+D*359//10000+D*359**2//(2*10**8)+D*359**3//(6*10**12)
    edges = [0, 96, 144, 168, 188, 202, 216]+list(range(217, 241)); worst = 0
    need(edges[0] == 0 and 2*edges[-1] == 480 and edges == sorted(edges), "cover")
    for lo, hi in zip(edges, edges[1:]):
        v = box(*torus((lo, 480), (hi, 480), N)); need(v <= limit, "cell %d" % lo); worst = max(worst, v)
    print("CELLS|count=%d|cover=(0,1/2]|largest_exp(e2)-1_1e9<=%d|allowed_1e9=%d|PASS"
          % (len(edges)-1, up((worst-D)*10**9, D), (limit-D)*10**9//D))
    t = torus((1, 2), (1, 2), N); v = box(*t)
    print("POINT|beta=1/2|x_1e9=%d|y1_1e9=%d|y2_1e9=%d|y3_1e9=%d|exp(e2)-1_1e9<=%d" % (tuple(up(s*10**9, D) for s in t)+(up((v-D)*10**9, D),)))
    print("RESULT|e(2)<=359/10000 for 0<beta<=1/2|PASS")


if __name__ == "__main__":
    main()
