"""Independent spacetime reconstruction. Integer arithmetic, no project imports.

Use --weights for the complete witness vectors. The constants are analytic
inputs. This checks finite inequalities, with no claim of proof automation.
"""
from collections import Counter, defaultdict
from itertools import combinations, product
from math import gcd
import sys


def check(ok, label):
    if not ok:
        raise ValueError(label)


def pow_nat(x, n):
    check(n >= 0, 'nonnegative exponent')
    a = 1
    for _ in range(n):
        a *= x
    return a


class Q:
    def __init__(self, n, d=1):
        check(d > 0, 'positive divisor')
        g = gcd(n, d)
        self.n, self.d = n // g, d // g

    def __str__(self):
        return str(self.n) + '/' + str(self.d)

    def __lt__(self, b):
        b = to_q(b)
        return self.n * b.d < self.d * b.n

    def __add__(self, b):
        b = to_q(b)
        return Q(self.n*b.d + self.d*b.n, self.d*b.d)

    def __mul__(self, b):
        b = to_q(b)
        return Q(self.n*b.n, self.d*b.d)

    __rmul__ = __mul__
    __radd__ = __add__

    def __sub__(self, b):
        return self + (-1)*b

    def __rsub__(self, b):
        return b + (-1)*self

    def rec(self):
        return Q(self.d, self.n)

    def ceil(self, scale):
        return (self.n*scale + self.d - 1) // self.d


def to_q(x):
    return x if isinstance(x, Q) else Q(x)


S = 1000000000000
BILLION = 1000000000
D = {(0,0,0), (2,1,2), (6,1,0), (6,3,1), (7,0,3),
     (8,3,2), (9,0,0), (9,1,1), (13,1,2), (14,0,2)}
J = {(6,3,3), (7,3,2), (8,3,0), (9,3,3)}
MASK = '3301202112021033'


def edge_type(e):
    x, axis = e
    tag = 0
    for k in x:
        tag = 2*tag + (k & 1)
    color = (sum(v//2 for v in x) + x[3]//2) % 4
    return tag, axis, color


def canonical(a, h):
    return (a//8, ((a >> 2) & 1) + 2*h, (a >> 1) & 1, a & 1)


def step(x, m):
    return tuple(y + int(k == m) for k, y in enumerate(x))


def rebase(edge, origin):
    x, mu = edge
    a, _, h = edge_type(origin)
    target = canonical(a, h)
    y = tuple(u - v + w for u,v,w in zip(x, origin[0], target))
    new = (y, mu)
    check(edge_type(new) == edge_type(edge), 'translation preserves orbit')
    return new


def factors():
    # Walk only 384 plaquette orbits. Translate each plaquette before grouping.
    stars = defaultdict(list)
    for a, h in product(range(16), range(4)):
        x = canonical(a, h)
        for m,n in combinations(range(4), 2):
            face = ((x,m), (x,n), (step(x,m),n), (step(x,n),m))
            root, = [e for e in face if int(MASK[edge_type(e)[0]]) == e[1]]
            stars[edge_type(root)].append(tuple(rebase(e,root) for e in face if e != root))
    check(len(stars) == 64, 'cover')
    groups, free = defaultdict(list), []
    for arms in stars.values():
        edges = {e for arm in arms for e in arm}
        check(len(arms) == 6 and len(edges) == 18, 'unique staples')
        hits = [e for e in edges if edge_type(e) in D]
        if not hits:
            free.append(arms)
            continue
        center, = hits
        translated = [tuple(rebase(e,center) for e in arm if e != center) for arm in arms]
        full = [arm for arm in translated if len(arm) == 3]
        pair, = [arm for arm in translated if len(arm) == 2]
        groups[edge_type(center)].append((full, pair))
    check(len(free) == 4 and set(groups) == D, 'factor inventory')
    check(all(len(branches) == 6 for branches in groups.values()), 'six branches')
    return free, list(groups.values())


def census():
    # Keep displacements signed and unwrapped even when the endpoint types agree.
    free, grouped = factors()
    stats = defaultdict(lambda: [0,0,0,0])
    counts = Counter()

    def push(e, f, cost):
        if e != f:
            i, j = edge_type(e), edge_type(f)
            check(i not in J or j not in J, 'separated cut')
            counts[i,j,f[0][3]-e[0][3],cost] += 1

    def direct(arms, slot):
        letters = [(e,k) for k,arm in enumerate(arms) for e in arm]
        hidden = [k for e,k in letters if edge_type(e) in J]
        check(len(hidden) <= 1, 'separation on direct factor')
        for e,k in letters:
            stats[edge_type(e)][slot] += 1
            for f,l in letters:
                averaged = (edge_type(e) not in J and edge_type(f) not in J
                            and (k in hidden or l in hidden))
                m = str(len(arms)-1)
                kind = ('P'+m if k == l else 'O'+m) if averaged else ('N'+m if k == l else 'F')
                push(e, f, kind)

    for arms in free:
        direct(arms, 0)
    for branches in grouped:
        score = Counter()
        letters = []
        for b, (arms, pair) in enumerate(branches):
            direct(arms, 1)
            for k, arm in enumerate(arms):
                for e in arm:
                    letters.append((e,b,k,False))
                    score[e] += 16
            for e in pair:
                stats[edge_type(e)][2] += 1
                letters.append((e,b,-1,True))
                score[e] += 67
        check(len(score) == 76, 'second support')
        check(sum(edge_type(e) in J for e in score) <= 1, 'separation on grouped factor')
        for e, v in score.items():
            stats[edge_type(e)][3] += v*v
        for e,b,k,r in letters:
            for f,c,l,s in letters:
                if b != c:
                    push(e,f,('II','IC','CC')[int(r)+int(s)])
                elif r and s:
                    push(e,f,'pair')
                elif r or s:
                    push(e,f,'grad')
                else:
                    push(e,f,'H')
                    if k == l:
                        push(e,f,'grad')
    check(len(stats) == 182 and J.issubset(stats), 'survivor dimension')
    check(max(r[3] for r in stats.values()) == 19602, 'row load')
    check(all(sum(r[:3]) == 6 for r in stats.values()), 'six occurrences')
    check(all(tuple(stats[j][:3]) in ((0,4,2),(2,3,1),(1,4,1)) for j in J), 'hidden type')
    totals = Counter()
    for (i,j,d,k),n in counts.items():
        totals[k] += n
        check(counts[j,i,-d,k] == n, 'reciprocal counts')
    check(totals == dict(N5=136,N4=1772,F=10968,P5=8,P4=28,O5=240,O4=672,
                         H=12600,grad=5400,II=67140,IC=17680,CC=1200,pair=120),
          'occurrence census')
    return {k:tuple(v) for k,v in stats.items()}, counts


def tariff(record, beta, mode):
    a,b,c,r = record
    t = beta*beta
    old = mode == 'PR22'
    e = Q(250*a + 181*b + 75*c,480)
    trace = Q(441*(25*a+19*b+25*c),1600*48)
    k = e if old or mode == 'ratio' else trace
    multiplier = (1-t*t*(k+Q(r,10000))*Q(1,2)).rec()

    def fixed(price):
        return (multiplier*price).ceil(S)

    def cov(price):
        return fixed(t*t*price*Q(1,3))

    q = Q(7217,25000)
    out = {}
    for m in (4,5):
        debit = Q(169,200) if old else Q(21,25)
        gain = 1 if old else Q(7,20)
        near = Q(m,4) - t*Q(m,96)*(debit*(m*m+1) - gain*m)
        out['N'+str(m)] = fixed(q*t*near)
        if old:
            pair = Q(m,20) + t*Q(m*m,80)
            other = Q(1,20) + t*Q(m*(12+11*m),960)
        else:
            pair = Q(167*m,4000) + t*Q(47*m*m,4000)
            other = Q(167,4000) + t*Q(47*m,4000)*(1+t*Q(m*m,8))
        out['P'+str(m)] = fixed(t*pair*Q(1,3))
        out['O'+str(m)] = fixed(t*other*Q(1,3))
    if old:
        out['F'] = fixed(q*t*Q(251,1000))
        h, i, g = cov(Q(71,1000)),cov(Q(161,10000)),cov(Q(161,400))
        out.update(H=h, II=i, IC=5*i, CC=25*i, grad=g, pair=25*h+5*g)
    else:
        f = Q(1,4) - t*Q(1,160)
        u = Q(5,4) - t*Q(1789,1920)
        rho = (1-Q(441,1024)*t*t).rec()
        h = Q(13,2500)+rho*t*u*Q(5,192)*max(
            Q(1319,100), Q(1629,100)*(1+t*Q(10,29)).rec()*(1+t*Q(10,29)).rec())
        x = rho*f*u*Q(1,4)
        y = rho*u*u*Q(1,4)
        out.update(F=fixed(q*t*f), H=cov(h), II=cov(rho*f*f*Q(1,4)), IC=cov(x),
                   CC=cov(y),grad=cov(5*x),pair=fixed(
                       t*(Q(201,800) + t*(Q(47,160)+y))*Q(1,3)))
    if mode == 'inherit':
        for m in ('4','5'):
            out['P'+m],out['O'+m] = out['N'+m],out['F']
    return out


def entries(data,beta,mode):
    stats,counts = data
    prices = {i:tariff(row,beta,mode) for i,row in stats.items()}
    out = Counter()
    for (i,j,d,k),n in counts.items():
        out[i,j,d] += n*prices[i][k]
    return out


def matrix(data, arcs, z):
    keep = sorted(set(data[0])-J)
    names = keep+sorted(J)
    index = {k:j for j,k in enumerate(names)}
    L = max(abs(k[2]) for k in arcs)
    check(L == 4,'leg displacement')
    p,q = z.n,z.d
    units = S*pow_nat(p*q,L)
    phase = {d:pow_nat(p,L+d)*pow_nat(q,L-d) for d in range(-L,L+1)}
    raw = [[0]*len(names) for _ in names]
    for (i,j,d),number in arcs.items():
        raw[index[i]][index[j]] += number*phase[d]
    n = len(keep)
    folded = [[x*units for x in row[:n]] for row in raw[:n]]
    for h in range(n,len(names)):
        for i in range(n):
            a = raw[i][h]
            if a:
                for j in range(n):
                    folded[i][j] += a*raw[h][j]
    return folded, units*units, keep


def ratios(m,unit,steps):
    sparse = [[(j,x) for j,x in enumerate(row) if x] for row in m]
    v = [S]*len(m)
    for k in range(steps+1):
        check(min(v)>0,'strict witness')
        w = [sum(x*v[j] for j,x in row) for row in sparse]
        if k == steps:
            break
        v = [x//unit for x in w]
    rr = [Q(x, y*unit) for x,y in zip(w,v)]
    return min(rr),max(rr),v


# The tilt parameters are constructive witnesses selected after a search.
CASES = (
    ('PR22',13,40,936668669,19,10),
    ('PR22',163,500,943493206,9,5),
    ('PR22',33,100,971156068,3,2),
    ('PR22',1,3,994660854,6,5),
    ('R3',13,40,900252039,2,1),
    ('R3',1,3,953833409,17,10),
    ('R3',169,500,984782198,4,3),
    ('R3',17,50,998257728,11,10)
)


def main():
    check(sys.argv[1:] in ([],['--weights']), 'usage: ym4_bridge72.py [--weights]')
    data = census()
    print('ORBITS|sites=64|plaquettes=384|removed=64,10,4|kept=178|leg_radius=4')
    for mode,u,v,peak,p,q in CASES:
        beta = Q(u,v)
        arcs = entries(data,beta,mode)
        for x,y in [(1,1),(p,q),(q,p)]:
            z = Q(x,y)
            m,unit,names = matrix(data,arcs,z)
            lower,upper,weights = ratios(m,unit,22 if x==y else 30)
            check(upper<1, 'positive row margin '+mode+' '+str(beta)+' '+str(z))
            if x == y:
                check(upper.ceil(BILLION) == peak, 'baseline endpoint')
            label = mode+'|beta='+str(beta)+'|z='+str(z)
            print('ROW|'+label+'|q_ceil_1e9='+str(upper.ceil(BILLION))+'|q='+str(upper))
            if '--weights' in sys.argv:
                for key,w in zip(names,weights):
                    print('VECTOR|'+label+'|'+','.join(map(str,key))+'|'+str(w))
        print('LOG_BOUND|'+mode+'|beta='+str(beta)+'|z='+str(Q(p,q))+
              '|two_times_diff_over_sum='+str(Q(2*(p-q),p+q)))
    beta = Q(17,50)
    for case in ['ratio','inherit']:
        raw = entries(data,beta,case)
        m,unit,names = matrix(data,raw,Q(1))
        low, _, _ = ratios(m,unit,24)
        check(Q(1) < low,'failed negative control')
        print('CONTROL|'+case+'|min_floor_1e9='+str(low.n*BILLION//low.d))
    raw = entries(data,beta,'R3')
    unsigned = Counter()
    for (i,j,d),n in raw.items():
        unsigned[i,j,abs(d)] += n
    for case,stencil,z in [('too_large',raw,Q(9,8)),('unsigned_legs',unsigned,Q(11,10))]:
        m,unit,names = matrix(data,stencil,z)
        low,high,_ = ratios(m,unit,32)
        check(Q(1) < low, 'tilt control')
        print('CONTROL|'+case+'|z='+str(z)+'|min_floor_1e9='+str(low.n*BILLION//low.d)
              +'|max_ceil_1e9='+str(high.ceil(BILLION)))
    print('PASS|integer_row_tests=24|sides=both|analytic_input=conditional|continuum=open')


if __name__ == '__main__':
    main()
