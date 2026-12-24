#!/usr/bin/env python3
"""Project review 90: closed surfaces in Z^4 counted exactly, and an SU(2) example against a product rule for surfaces without a common plaquette.
Closed surface here: a nonempty set of plaquettes in which every link lies in an even number of plaquettes, connected through links. c(A) counts the sets
with A plaquettes that contain one fixed plaquette. Branched surfaces with higher spins are not counted. Integers only."""
import itertools

DIM = 4


def need(ok, label):
    if not ok:
        raise ArithmeticError(label)


def step(x, i, by=1):
    return tuple(v+by*(k == i) for k, v in enumerate(x))


def links(p):
    x, m, n = p; return ((x, m), (x, n), (step(x, m), n), (step(x, n), m))


def around(l):
    """the six plaquettes at a link"""
    x, m = l; out = []
    for n in range(DIM):
        if n != m:
            a, b = min(m, n), max(m, n); out += [(x, a, b), (step(x, n, -1), a, b)]
    return out


def closed_surfaces(root, most):
    """complete the least open link in every way; a plaquette refused once stays refused, so every set is found"""
    found = {}

    def go(now, odd, refused):
        if odd:
            if len(odd) > 4*(most-len(now)):
                return
            choice = around(min(odd))
        else:
            found.setdefault(len(now), set()).add(now)
            if len(now) >= most:
                return
            choice = sorted({q for p in now for l in links(p) for q in around(l)}-now)
        seen = set(refused)
        for p in choice:
            if p not in now and p not in seen:
                go(now | {p}, odd ^ frozenset(links(p)), frozenset(seen)); seen.add(p)
    go(frozenset([root]), frozenset(links(root)), frozenset()); return {a: len(s) for a, s in sorted(found.items())}


def cube(d, side):
    """the unit cube on the plaquette (0; 0, 1) in direction d, on the given side"""
    base = step((0,)*DIM, d, 0 if side > 0 else -1); dirs = sorted((0, 1, d)); out = set()
    for a, b in itertools.combinations(dirs, 2):
        c = [k for k in dirs if k not in (a, b)][0]; out |= {(base, a, b), (step(base, c), a, b)}
    return out


def product_rule():
    """P = (0; 0, 1). A = the cubes in directions +2 and -2 without P, area 10. B = the cube in direction +3 with P, area 6.
    The links of A and B meet only in the boundary of P. After integrating its other links, an open box of five plaquettes is 2 u^5 chi_1(W), W the holonomy of P.
    So the weights are Haar integrals of powers of chi_1: int chi_1^2 = 1, int chi_1^4 = 2."""
    P = ((0,)*DIM, 0, 1); A = (cube(2, 1) | cube(2, -1))-{P}; B = cube(3, 1); touch = lambda S: {l for p in S for l in links(p)}
    even = lambda S: all(sum(l in links(p) for p in S) % 2 == 0 for l in touch(S))
    need((len(A), len(B)) == (10, 6) and even(A) and even(B) and not A & B and P in B and touch(A) & touch(B) == set(links(P)), "geometry")
    haar = {2: 1, 4: 2}                                                      # multiplicity of the trivial representation in the tensor powers of spin 1/2
    row = {0: 1}
    for k in range(1, 5):
        new = {}
        for j, m in row.items():
            for i in (j-1, j+1):
                if i >= 0:
                    new[i] = new.get(i, 0)+m
        row = new; need(k not in haar or row.get(0, 0) == haar[k], "Haar integral")
    return 2*2*haar[2], 2*2*haar[2], 2*2*2*2*haar[4]


def meeting():
    """unit cubes that share a link with one unit cube, itself included"""
    home = frozenset(cube(2, 1)); mine = {l for p in home for l in links(p)}; near = set()
    for p in {q for l in mine for q in around(l)}:
        x, m, n = p
        for d in range(DIM):
            if d not in (m, n):
                for base in (x, step(x, d, -1)):
                    out = set(); dirs = sorted((m, n, d))
                    for a, b in itertools.combinations(dirs, 2):
                        c = [k for k in dirs if k not in (a, b)][0]; out |= {(base, a, b), (step(base, c), a, b)}
                    near.add(frozenset(out))
    need(home in near, "home"); return len(near)


def main():
    c = closed_surfaces(((0,)*DIM, 0, 1), 12); need(set(c) == {6, 10, 12}, "areas")
    print("COUNTS|dimension=4|through_one_plaquette|"+"|".join("c(%d)=%d" % t for t in c.items())+"|cubes_sharing_a_link_with_a_cube=%d" % meeting())
    a, b, both = product_rule(); need(both != a*b, "example")
    print("SU2|A=area_10,weight=%d*u^10|B=area_6,weight=%d*u^6|common_plaquettes=0|product=%d*u^16|true=%d*u^16|PRODUCT_RULE_FAILS" % (a, b, a*b, both))
    print("RESULT|surfaces without a common plaquette do not multiply|PASS")


if __name__ == "__main__":
    main()
