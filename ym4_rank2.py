"""Two exact link integrations for 4D SU(2), finite checks for the 13/40 proposal.

Run python3 -I -B ym4_rank2.py with Python 3.10+ (standard library).
Optional --weights prints all 182 integer weights. No network, random seed,
external data, optimizer or assertions. See the accompanying mathematical proof
for the conditional estimates, Gibbs comparison and stochastic-gap lift.
The program proves finite identities and inequalities, not functional analysis.
"""
from collections import Counter
from functools import lru_cache, total_ordering
from hashlib import sha256
from itertools import product, combinations
from math import gcd, factorial, comb
import sys


def check(ok, message):
    if not ok:
        raise ValueError(message)


def rejected(fn, reason):
    try:
        fn()
    except ValueError as exc:
        check(str(exc) == reason, "wrong control failure")
        return
    raise ValueError("mutation accepted " + reason)


@total_ordering
class Q:
    def __init__(self, n, d=1):
        check(type(n) is int and type(d) is int and d > 0, "integer pair")
        k = gcd(n, d)
        self.n, self.d = n // k, d // k

    def __neg__(self):
        return Q(-self.n, self.d)

    def __add__(self, x):
        x = rat(x)
        return Q(self.n*x.d + self.d*x.n, self.d*x.d)

    __radd__ = __add__

    def __sub__(self, x):
        return self + (-x)

    def __rsub__(self, x):
        return (-self) + x

    def __mul__(self, x):
        x = rat(x)
        return Q(self.n*x.n, self.d*x.d)

    __rmul__ = __mul__

    def inv(self):
        return Q(self.d, self.n)

    def __lt__(self, x):
        x = rat(x)
        return self.n*x.d < x.n*self.d

    def __eq__(self, x):
        x = rat(x)
        return (self.n, self.d) == (x.n, x.d)

    def up(self, scale):
        return -((-self.n * scale) // self.d)

    def __str__(self):
        return str(self.n) + "/" + str(self.d)


def rat(x):
    return x if isinstance(x, Q) else Q(x)


def power(x, n):
    y = 1
    for _ in range(n):
        y *= x
    return y


def sq(x):
    return x*x


def exp_cap(x, degree=12):
    check(0 <= x < degree + 2, "exponential domain")
    v = y = Q(1)
    for k in range(1, degree + 1):
        v *= x*Q(1, k)
        y += v
    return y + v*x*Q(1, degree+1)*(1-x*Q(1, degree+2)).inv()


T = Q(169,1600)
D = Q(17,20)
F = Q(251,1000)
C = Q(161,10000)
H = Q(69,1000)
EX = Q(511,500)
SIG = Q(27,50)
RSQ = Q(57736,100000)
UNIT = 1000000000000


def N(m, t):
    return Q(m,4) + t*Q(1,96)*(m*m - D*m*(1+m*m))


def scalar_checks():
    t = T
    r = Q(4,5)
    check(t == sq(Q(13,40)) and 36*t <= 4 and Q(15,2)*t < r, "domains")
    check(3*sq(RSQ) > 1 and 1 > RSQ > 0, "root")
    check(Q(1,4)+sq(r)*Q(1,16) <= sq(SIG), "linear moment")
    check(1+sq(r)*Q(1,2)*(1-sq(r)*Q(1,12)).inv() < Q(11,8), "cosh")
    check(Q(11,8*24) < sq(Q(1,4)) and Q(11,8*8) < sq(Q(5,12)), "mixed moments")
    # All-orders arguments are written out in the note.
    check(2*Q(3,14)-4*Q(1,96) > 0 and Q(1,96*8) == Q(1,768), "Riccati")
    check(D*(96+6*26*t) < 96 and 2*t*25*Q(1,96) < Q(3,14), "deficit and PSD")
    check(Q(1,4) - t*D*76*Q(1,96) > 0, "N increasing")
    for m in (4,5):
        check(2*N(m,t)-Q(m,4) > 0, "tN increasing")
    ell = Q(5,3)*(1+25*t*Q(1,8))
    check(Q(1,4)+t*Q(1,96)*(sq(ell)*(4*D).inv()-D) < F, "F cap")
    u = Q(25,16)*sq(t)
    e = (1-u).inv()
    check(e < sq(Q(101,100)) and e*sq(F)*Q(1,4) < C < sq(Q(127,1000)), "cross")
    check(exp_cap(Q(25,2)*t) < 4, "variance ratios")
    for m, low in ((4,0),(5,9)):
        # If |p| >= 4 then |p+z|^2 >= 9. Use the all-t cap
        # on the product t times the slope, not the endpoint slope alone.
        f = 1+low*t*Q(1,26)
        slope = (96*sq(f)).inv()
        check(low*t < 26 and 2*t*25*Q(1,768) <= slope, "slope")
        v = Q(101,100)*slope*(6*m*SIG+Q(5,6))
        check(25*t*Q(127,1000)*v+Q(3,4)*C < H, "self")
    check(r*Q(1,4)+e-1 < Q(11,50) and e*sq(SIG) < Q(3,10), "z moments")
    check(16+8*Q(11,50)+Q(3,10) < Q(181,10), "intact moment")
    for m, cap in ((1,16),(5,67)):
        check(Q(101,100)*(Q(m,8)+2*t*25*SIG*Q(1,96)) < Q(cap,100), "hidden score")
    check(exp_cap(27*t) < 18 and exp_cap(Q(39,10)) < 50, "star costs")
    check(1+76*18*Q(1000,3) == 456001 and 1+18*50*456001 == 410400901, "lifts")
    z = sq(Q(79,250))
    check(3*sq(z*(Q(25,4)-Q(7,2)*z)*(1+Q(25,16)*sq(z))) > 1, "old test")
    print("SCALARS|T=169/1600|F=251/1000|cross=161/10000|self=69/1000|exp_cap=511/500")


# Index a parity vector with the first coordinate most significant.
COVER = "3301202112021033"
CUT = ((0,0,0), (2,1,2), (6,1,0), (6,3,1), (7,0,3),
       (8,3,2), (9,0,0), (9,1,1), (13,1,2), (14,0,2))
BITS = tuple(product((0,1), repeat=4))
AX = range(4)


def typ(e):
    x, m = e
    a = sum((x[i] % 2) << (3-i) for i in AX)
    h = sum((1,1,1,2)[i]*(x[i]//2) for i in AX) % 4
    return a, m, h


def first(e):
    a,m,_ = typ(e)
    return m == int(COVER[a])


def shift(x, m, d):
    return tuple(v + d*(m == j) for j, v in enumerate(x))


def plaquette(x, i, j):
    return ((x,i), (shift(x,i,1),j), (shift(x,j,1),i), (x,j))


@lru_cache(maxsize=None)
def faces(e):
    x,i = e
    return tuple(plaquette(y,i,j) for j in AX if i != j for y in (x,shift(x,j,-1)))


@lru_cache(maxsize=None)
def incident(e):
    check(not first(e), "incident domain")
    out = []
    for p in faces(e):
        s, = [v for v in p if first(v)]
        out.append(s)
    check(len(set(out)) == 6, "distinct factors")
    return tuple(out)


@lru_cache(maxsize=None)
def triples(s):
    check(first(s), "first layer")
    parts = tuple(tuple(v for v in p if v != s) for p in faces(s))
    all_links = set(sum(parts, ()))
    check(len(all_links)==18 and not any(map(first,all_links)), "disjoint staples")
    return parts


def rep(a, h):
    return shift(BITS[a], 0, 2*h)


def reps():
    return [(rep(a,h),m) for a in range(16) for m in AX for h in AX]


def check_cut(cut):
    old = [s for s in reps() if first(s)]
    counts = []
    check(len(old)==64 and len(set(cut))==len(cut)
          and set(cut) <= {typ(x) for x in reps() if not first(x)}, "cut domain")
    for s in old:
        counts.append(sum(typ(x) in cut for group in triples(s) for x in group))
    check(max(counts)<=1, "collision")
    check(counts.count(1)==60 and counts.count(0)==4, "coverage")


def geometry():
    check_cut(CUT)
    # An independent scan over every plaquette in the Cartesian period.
    counts, touched = Counter(), Counter()
    for x in product(range(8), repeat=4):
        for m in AX:
            a,m1,h = typ((x,m))
            counts[(a,m1,h)] += 1
        for i,j in combinations(AX,2):
            p = plaquette(x,i,j)
            check(sum(map(first,p))==1, "cover")
            s, = [u for u in p if first(u)]
            s8 = tuple(v % 8 for v in s[0]), s[1]
            touched[s8] += sum(typ(u) in CUT for u in p)
    check(len(counts)==256 and set(counts.values())=={64}, "multiplicities")
    check(Counter(touched.values())=={0:256,1:3840}, "period coverage")
    for e in CUT:
        rejected(lambda: check_cut(tuple(v for v in CUT if e!=v)), "coverage")
    extra = next(typ(e) for e in reps() if not first(e) and typ(e) not in CUT)
    rejected(lambda: check_cut(CUT+(extra,)), "collision")
    print("CUT|period_plaquettes=24576|sites=64|first=64|second=10|surviving=182|hit=60|unhit=4")


@lru_cache(maxsize=None)
def cut_link(s):
    found = [x for f in triples(s) for x in f if typ(x) in CUT]
    check(len(found)<=1, "collision")
    return found[0] if found else None


@lru_cache(maxsize=None)
def cluster(d):
    # Each word records five link occurrences. Order and orientations
    # drop out of these norm bounds. Never collapse repeated occurrences.
    out = []
    for s in incident(d):
        check(cut_link(s)==d, "hidden factor")
        tr = triples(s)
        broken, = [p for p in tr if d in p]
        companions = tuple(x for x in broken if x!=d)
        out.append(tuple(p+companions for p in tr if d not in p))
    mult = Counter(y for branch in out for path in branch for y in path)
    check(len(mult)==76 and sum(mult.values())==150, "cluster support")
    return tuple(out)


def stencil(i):
    # Six tensor entries per physical ordered pair. The last one counts
    # derivatives on the same transported word, in addition to its Hessian.
    row = {}
    def add(j, slot):
        if j == i:
            return
        if j not in row:
            check(not first(j) and typ(j) not in CUT, "hidden neighbour")
            check(max(abs(x-y) for x,y in zip(i[0],j[0])) <= 4, "range")
            row[j] = [0]*6
        row[j][slot] += 1
    a, intact, broken = 0, Counter(), Counter()
    for s in incident(i):
        d = cut_link(s)
        chunks = [p for p in triples(s) if d not in p]
        if d is None:
            a += 1
        elif not any(i in p for p in chunks):
            broken[d] += 1
            continue
        else:
            intact[d] += 1
        for p in chunks:
            for j in p:
                add(j, 6-len(chunks) if i in p else 2)
    hi = 0
    for d in set(intact) | set(broken):
        paths = cluster(d)
        count = 0
        for k,branch in enumerate(paths):
            for l,word in enumerate(branch):
                if i not in word:
                    continue
                count += 1
                for r,other in enumerate(paths):
                    for v,target in enumerate(other):
                        for j in target:
                            add(j, 3 if k==r else 4)
                            if k==r and l==v:
                                add(j, 5)
        check(count==intact[d]+5*broken[d], "path counts")
        hi += sq(16*intact[d]+67*broken[d])
    b, c = sum(intact.values()), sum(broken.values())
    check(a+b+c==6 and b+c>0, "incident count")
    lo = 250*a+181*b+75*c
    omega = sq(T)*(Q(lo,480) + Q(hi,10000))*Q(1,2)
    check(omega < 1 and (1-omega).inv() < EX, "tilt cost")
    return row, (a,b,c), omega


def assemble_counts():
    links = {typ(e):e for e in reps() if not first(e) and typ(e) not in CUT}
    labels = sorted(links)
    index = {e:k for k,e in enumerate(labels)}
    size = len(labels)
    check(size==182, "type count")
    folded = [[[0]*6 for _ in labels] for _ in labels]
    histogram, totals = Counter(), [0]*6
    w = Q(0)
    for i,lab in enumerate(labels):
        row, count, osc = stencil(links[lab])
        w = max(w,osc)
        histogram[count] += 1
        for j,z in row.items():
            # This fold is AFTER deleting the physical diagonal.
            dest = folded[i][index[typ(j)]]
            for r in range(6):
                dest[r] += z[r]
                totals[r] += z[r]
    for i,j in combinations(range(size),2):
        check(folded[i][j]==folded[j][i], "transpose")
    check(histogram=={(0,5,1):58,(0,6,0):46,(1,4,1):34,(1,5,0):26,
                      (0,4,2):12,(2,3,1):4,(2,4,0):2}, "local census")
    # Baseline and same-word counts by double counting.
    check(totals[:3]==[4*18*2,60*15*2,4*18*15+60*15*12], "baseline counts")
    check(totals[3]==60*(25*25-15-2*25) and totals[5]==60*5*5*4, "word counts")
    check(w==Q(3239702791,153600000000), "worst log tilt")
    check(sum(folded[i][i][4] for i in range(size))==24, "translated neighbours")
    print("PATHS|cluster_links=76|word_slots=150|counts="+",".join(map(str,totals))+"|osc="+str(w))
    return folded,labels


def torus_recount(folded, labels):
    # Second construction. Traverse once per factor orbit on an actual 8^4
    # torus, with positive links numbered by coordinates and axis. Build
    # multiplicities by outer products of five-letter paths. Do not call
    # incident(), triples(), cluster() or stencil().
    sites = tuple(product(range(8), repeat=4))
    def advance(p, m):
        q = list(p)
        q[m] = (q[m]+1)%8
        return tuple(q)
    def key(e):
        (x,y,z,w),m = e
        return ((x%2)*8+(y%2)*4+(z%2)*2+w%2, m,
                (x//2+y//2+z//2+2*(w//2))%4)
    stars, dep = {}, {}
    for p in sites:
        for j,k in combinations(AX,2):
            square = ((p,j),(advance(p,j),k),(advance(p,k),j),(p,k))
            source, = [e for e in square if int(COVER[key(e)[0]])==e[1]]
            stars.setdefault(source,[]).append(tuple(e for e in square if e!=source))
    check(len(stars)==4096, "torus size")
    slots = [[[0]*6 for _ in labels] for _ in labels]
    idx = {v:i for i,v in enumerate(labels)}
    def count(letters, k, sign):
        ns = Counter(letters)
        for i, a in ns.items():
            dest = slots[idx[key(i)]]
            for j,b in ns.items():
                if i!=j:
                    dest[idx[key(j)]][k] += sign*a*b
    seen = set()
    for s,groups in stars.items():
        check(len(groups)==6, "torus incidence")
        removed = [e for g in groups for e in g if key(e) in CUT]
        if removed:
            d, = removed
            dep.setdefault(d,[]).append([g for g in groups if d not in g])
        if key(s) in seen:
            continue
        seen.add(key(s))
        live = [g for g in groups if not any(key(e) in CUT for e in g)]
        count(sum(live,()),2,1)
        for g in live:
            count(g,6-len(live),1)
            count(g,2,-1)
    check(len(seen)==64 and len(dep)==640, "torus hits")
    used = set()
    for d,six in dep.items():
        check(len(six)==6 and all(len(a)==5 for a in six), "torus hidden")
        if key(d) in used:
            continue
        used.add(key(d))
        # Find each affected star directly from its broken triple.
        grouped = []
        for s, parts in stars.items():
            companion = [p for p in parts if d in p]
            if not companion:
                continue
            g, = companion
            paths = [p+tuple(e for e in g if e!=d) for p in parts if p!=g]
            q = sum(paths,())
            grouped.append(q)
            for path in paths:
                count(path,5,1)
            count(q,3,1)
            count(q,4,-1)
        check(len(grouped)==6, "six branches")
        count(sum(grouped,()),4,1)
    check(len(used)==10 and slots==folded, "independent census")
    digest = sha256(b"".join(n.to_bytes(4,"little") for r in slots for z in r for n in z)).hexdigest()
    check(digest=="d39223f28ce2efe7460d3100d1472670ace4fae2e4ca4b16677f9056e5a58eca","count fingerprint")
    print("RECOUNT|entries=198744|mismatches=0|sha256="+digest)



def coefficients(t):
    check(0 <= t <= T, "endpoint domain")
    out = [EX*t*v*RSQ*Q(1,2) for v in (N(5,t),N(4,t),F)]
    out.extend(EX*sq(t)*v*Q(1,3) for v in (H,C,25*C))
    caps = [z.up(UNIT) for z in out]
    if t==T:
        check(caps == [36021765806,29729447508,7821823933,262247995,61191199,1529779969],
              "upward coefficients")
    return caps


def matrix(folded, t):
    co = coefficients(t)
    return [[sum(a*b for a,b in zip(pair,co)) for pair in row] for row in folded]


def apply(mat,vec):
    return [sum(x*y for x,y in zip(row,vec)) for row in mat]


def check_rows(mat, vec, cap):
    check(len(mat)==len(vec)==182 and min(vec)>0, "positive weights")
    prod = apply(mat,vec)
    worst = max(Q(x,UNIT*y) for x,y in zip(prod,vec))
    check(worst < cap, "weighted comparison")
    return worst


def weighted(folded, labels, detail):
    for beta,target in ((Q(79,250),Q(936,1000)),(Q(13,40),Q(997,1000))):
        t = sq(beta)
        mat = matrix(folded,t)
        ones = [1]*len(labels)
        raw = Q(max(apply(mat,ones)),UNIT)
        check(raw>1, "unweighted control")
        vec = [UNIT]*len(ones)
        for _ in range(14):
            vec = [v//UNIT for v in apply(mat,vec)]
        w = check_rows(mat,vec,target)
        rejected(lambda:check_rows(mat,ones,target),"weighted comparison")
        if t==T:
            bad = vec[:]
            bad[0] //= 2
            rejected(lambda:check_rows(mat,bad,target),"weighted comparison")
            print("COEFFICIENTS|scale="+str(UNIT)+"|ceil="+",".join(map(str,coefficients(t))))
            if detail:
                for lab, x in zip(labels,vec):
                    print("WEIGHT|"+",".join(map(str,lab))+"|"+str(x))
        pin = sha256(",".join(map(str,vec)).encode("ascii")).hexdigest()
        print("ROWS|beta="+str(beta)+"|unweighted="+str(raw)+"|weighted="+str(w)
              +"|cap="+str(target)+"|weight_sha256="+pin)
    rejected(lambda:coefficients(Q(1,9)), "endpoint domain")


def zcoeff(k):
    return Q(1,power(4,k)*factorial(k)*factorial(k+1))


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


@lru_cache(maxsize=None)
def moment(vectors):
    # S^3 moment contraction by pairing with the first entry.
    k = len(vectors)
    if k==0:
        return Q(1)
    if k%2:
        return Q(0)
    return Q(1,k+2)*sum(dot(vectors[0],vectors[j])*moment(vectors[1:j]+vectors[j+1:])
                         for j in range(1,k))


def series(rs, degree):
    # Truncated polynomial indexed by (degree in t, list of z-linear factors).
    table = {(0,()):Q(1)}
    for v in rs:
        out = {}
        for (j,vs),c in table.items():
            for k in range(degree-j+1):
                for a in range(k+1):
                    key = j+k, vs+(v,)*a
                    b = zcoeff(k)*comb(k,a)*power(2,a)*power(1+dot(v,v),k-a)
                    out[key] = out.get(key,0)+b*c
        table = out
    coef = [Q(0)]*(degree+1)
    for (k,vs),c in table.items():
        coef[k] += c*moment(vs)
    return coef


def haar():
    # Independent integral checks. The proof of the all-orders identity uses Fubini.
    for v in ((0,0,0,0),(1,2,1,-1),(5,0,0,0)):
        vals = series([v],8)
        for k in range(9):
            exact = sum(zcoeff(a)*power(dot(v,v),a)*zcoeff(k-a) for a in range(k+1))
            check(vals[k]==exact, "one branch identity")
    rs = [(3,1,1,0),(-1,0,2,0),(0,0,-1,0),(2,2,0,1),(1,0,0,0),(-3,0,1,1)]
    vals = series(rs,4)
    linear = sum(1+dot(v,v) for v in rs)*Q(1,8)
    cross = sum(dot(v,w) for v,w in combinations(rs,2))*Q(1,64)
    log2 = cross-sum(1+sq(dot(v,v)) for v in rs)*Q(1,384)
    check(vals[0]==1 and vals[1]==linear and vals[2]-sq(linear)*Q(1,2)==log2, "mixed expansion")
    check(cross==Q(-3,32) and vals[3:]==[Q(13001,576),Q(14072507,552960)], "correlation needed")
    print("HAAR|single_through=8|mixed_through=2|nonzero_cross="+str(cross)
          +"|six_factor_series="+",".join(map(str,vals)))


def main():
    check(sys.argv[1:] in ([],["--weights"]), "use --weights or no arguments")
    scalar_checks()
    geometry()
    haar()
    folded, labels = assemble_counts()
    torus_recount(folded, labels)
    weighted(folded, labels, len(sys.argv)>1)
    print("LIFT|conditional_on_analysis=YES|inverse_gap_lt=410400901|generator=rate_one_per_link")
    print("PASS|finite_replay_only=YES|spatial_mixing=WRITTEN|transfer_matrix_and_continuum=OPEN")


if __name__ == "__main__":
    main()
