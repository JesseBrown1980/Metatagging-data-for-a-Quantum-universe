"""Exact checks for the conditional-variance supplement to YM4 rank 2.

Python 3.10+, standard library. Run python3 -I -B ym4_projection_lift.py.
The analytic lemma and the rank-two comparison are written inputs.
The optional --base switch verifies the original ym4_rank2.py next to
this program. The default checks here require no other file.
"""
from collections import Counter
from functools import lru_cache
from itertools import product
from math import gcd
from pathlib import Path
import hashlib
import subprocess
import sys


def need(condition, reason):
    if not condition:
        raise ValueError(reason)


def mul(a, b):
    n, d = a[0]*b[0], a[1]*b[1]
    need(n >= 0 and d > 0, "nonnegative rational")
    g = gcd(n, d)
    return n//g, d//g


def plus_one(a):
    return a[0]+a[1], a[1]


def less(a, b):
    return a[0]*b[1] < a[1]*b[0]


def lift(b, a, total_multiplier):
    return plus_one(mul(b, plus_one(mul(a, (total_multiplier, 1)))))


def at_most(a, n):
    need(less(a, (n, 1)), "inverse bound")


def fmt(a):
    return str(a[0]) + "/" + str(a[1])


COVER = "3301202112021033"
CUT = {(0,0,0), (2,1,2), (6,1,0), (6,3,1), (7,0,3),
       (8,3,2), (9,0,0), (9,1,1), (13,1,2), (14,0,2)}


def kind(edge):
    (x, y, z, w), direction = edge
    parity = 8*(x % 2) + 4*(y % 2) + 2*(z % 2) + w % 2
    height = (x//2 + y//2 + z//2 + 2*(w//2)) % 4
    if direction == int(COVER[parity]):
        return 1
    return 2 if (parity, direction, height) in CUT else 0


def shift(x, axis, offset):
    return x[:axis] + (x[axis]+offset,) + x[axis+1:]


def plaquettes(edge):
    x, m = edge
    for n in range(4):
        if m != n:
            for p in (x, shift(x, n, -1)):
                yield (p, m), (p, n), (shift(p, m, 1), n), (shift(p, n, 1), m)


@lru_cache(None)
def first_star(s):
    parts = [frozenset(square) - {s} for square in plaquettes(s)]
    full = frozenset().union(*parts)
    need(len(full) == 18 and all(kind(e) != 1 for e in full), "first support")
    hits = [e for e in full if kind(e) == 2]
    need(len(hits) <= 1, "packing")
    broken = next((group for group in parts if hits and hits[0] in group), None)
    return full, hits[0] if hits else None, broken


def sources(edge):
    result = set()
    for square in plaquettes(edge):
        s, = [v for v in square if kind(v) == 1]
        result.add(s)
    need(len(result) == 6, "six distinct sources")
    return result


@lru_cache(None)
def score(i):
    need(kind(i) == 0, "survivor")
    by_hidden = Counter()
    for s in sources(i):
        full, d, broken = first_star(s)
        need(i in full, "incidence")
        if d is not None:
            by_hidden[d] += 67 if i in broken else 16
    return sum(v*v for v in by_hidden.values()), frozenset(by_hidden)


def census():
    # Representatives of the 64-site cell, with actual neighbouring
    # coordinates retained through the entire two-hop calculation.
    reps = [(shift(x, 0, 2*h), m) for x in product(range(2), repeat=4)
            for h in range(4) for m in range(4)]
    need(Counter(map(kind, reps)) == {0:182, 1:64, 2:10}, "cell")
    row_values = []
    loads = []
    for edge in reps:
        if kind(edge) == 0:
            value, incident = score(edge)
            row_values.append(value)
            need(len(incident) <= 6, "excess hidden sites")
        elif kind(edge) == 2:
            neighbours = set()
            for s in sources(edge):
                full, d, _ = first_star(s)
                need(d == edge, "star label")
                neighbours.update(full - {d})
            need(len(neighbours) == 76, "second support")
            load = 0
            for i in neighbours:
                value, incident = score(i)
                need(edge in incident, "reciprocity")
                load += value
            loads.append(load)
    need(max(row_values) == 19602, "row cap")
    need(sorted(loads) == sorted([394911,426984,440908,481584,513903]*2), "group loads")
    print("CENSUS|scale=10000|rows=182|neighbours=76|row_max="+str(max(row_values))
          +"|loads="+",".join(str(v) for v in sorted(loads)))
    return max(row_values), max(loads)


def binary_controls():
    # For each positive 2-by-2 table and test function f=(0,x,y,z),
    # rho^2 = determinant^2 / product of the four marginal weights.
    # Clear denominators before comparing G <= sqrt(1+A) D_X + sqrt(A) D_H.
    # A = rho^2 / (1-rho^2). Include the case rho=0.
    cases = rejected = 0
    for a,b,c,d in product(range(1,5), repeat=4):
        r, s, u, v = a+b, c+d, a+c, b+d
        n = r+s
        determinant = a*d-b*c
        p = determinant*determinant
        q = r*s*u*v
        need(p < q, "strictly positive law")
        for x,y,z in product(range(-2,3), repeat=3):
            # Multiply the three squared norms by n^2 r s u v.
            diff = b*x*s - (c*y+d*z)*r
            g = diff*diff*u*v
            dx = n*r*s*(a*c*y*y*v + b*d*(x-z)*(x-z)*u)
            dh = n*u*v*(a*b*x*x*s + c*d*(y-z)*(y-z)*r)
            lhs = (q-p)*g-q*dx-p*dh
            need(lhs <= 0 or lhs*lhs <= 4*q*dx*p*dh, "two-block projection")
            cases += 1
            if g > dx:
                rejected += 1
    need(cases == 32000 and rejected > 0, "binary controls")
    print("BINARY|tables=256|tests=32000|violations=0|zero_correlation_mutation_fails="
          +str(rejected))


def compare():
    row, load = census()
    t = (169,1600)
    # exp(u) <= 1/(1-u), u = 25*T^2/16.
    x,y = mul((25,16),mul(t,t))
    e = (y,y-x)
    # First lift A_i = k * (10000 U_i). Second lift A_i = e*T/2.
    k = mul(mul((511,500),mul(t,t)),(1,30000))
    second = mul(mul(e,t),(1,2))
    need(less(second,(27,500)), "second cap")
    need(less(mul(k,(row,1)), (3,200)), "first cap")
    need(less(mul(k,(39204,1)), (3,200)), "coarse first cap")
    b0 = (1000,3)
    b1 = lift(b0,(3,200),77)
    b2 = lift(b1,(27,500),19)
    at_most(b2,1500)
    print("COARSE|inverse_lt="+fmt(b2)+"|target=1500|conditional=YES")
    # Post-census estimate. Both row and load contribute, once each.
    b1 = lift(b0,k,row+load)
    b2 = lift(b1,second,19)
    at_most(b1,402)
    at_most(b2,814)
    print("LOCAL|first_inverse_lt="+fmt(b1)+"|full_inverse_lt="+fmt(b2)
          +"|target=814|conditional=YES")
    # Use the precise upper-matrix ratio instead of 997/1000.
    n,d = 209615401896832063715997,210254477561000000000000
    need(n*1000 < 997*d, "base row")
    b1 = lift((d,d-n),k,row+load)
    b2 = lift(b1,second,19)
    at_most(b1,397)
    at_most(b2,803)
    need(not less(b2,(802,1)), "tighter target control")
    print("PRECISE|first_inverse_le="+fmt(b1)+"|full_inverse_le="+fmt(b2)
          +"|inverse_lt=803|bound_below_802=NO|conditional=YES")


def base():
    path = Path(__file__).resolve().with_name("ym4_rank2.py")
    need(hashlib.sha256(path.read_bytes()).hexdigest() ==
         "8d493539b858d43a3a55765fd1e81943629e8304c16ffdde114391a8caaf127a", "checker hash")
    out = subprocess.run([sys.executable, "-I", "-B", "-O", str(path), "--weights"],
                         check=True, stdout=subprocess.PIPE).stdout
    need(hashlib.sha256(out).hexdigest() ==
         "1a3cece83dfc41fc925df907ce8fa486cd0063eb4fc479c21faaa803cfcbd35a", "base replay")
    print("BASE|checker_and_weights=PASS")


if __name__ == "__main__":
    need(sys.argv[1:] in ([], ["--base"]), "use --base or no arguments")
    if sys.argv[1:]:
        base()
    compare()
    binary_controls()
    print("PASS|integer_arithmetic_only=YES|analysis=WRITTEN|physical_gap=OPEN|continuum=OPEN")
