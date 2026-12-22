"""Independent finite checks for the 22 December 2026 follow-up to Review 68.

Python 3.10+. No packages or data files needed. Use --weights for both
positive comparison vectors and --base to replay a sibling ym4_rank2.py.
Integer checks verify the inputs and the arithmetic of the written argument.
They do not formalize the analysis. See YM4-review68-followup.pdf.
"""
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import combinations, product
from math import gcd, comb, factorial
from pathlib import Path
import subprocess
import sys


def need(ok, why):
    if not ok:
        raise ValueError(why)


def sq(x):
    return x*x


def power(x, n):
    p = 1
    for _ in range(n):
        p *= x
    return p


class R:
    def __init__(self, n, d=1):
        need(type(n) is int and type(d) is int and d > 0, 'integer fraction')
        k = gcd(n, d)
        self.n, self.d = n//k, d//k

    def __add__(self, b):
        b = rat(b)
        return R(self.n*b.d+self.d*b.n, self.d*b.d)

    __radd__ = __add__

    def __neg__(self):
        return R(-self.n, self.d)

    def __sub__(self, b):
        return self+(-b)

    def __rsub__(self, b):
        return (-self)+b

    def __mul__(self, b):
        b = rat(b)
        return R(self.n*b.n, self.d*b.d)

    __rmul__ = __mul__

    def inv(self):
        return R(self.d, self.n)

    def __lt__(self, b):
        b = rat(b)
        return self.n*b.d < self.d*b.n

    def __gt__(self, b):
        return rat(b) < self

    def up(self, scale):
        return -((-self.n*scale)//self.d)

    def __str__(self):
        return str(self.n)+'/'+str(self.d)


def rat(a):
    return a if isinstance(a, R) else R(a)


def reject(op, reason):
    try:
        op()
    except ValueError as error:
        need(str(error) == reason, 'unexpected failure')
        return
    raise ValueError('control accepted '+reason)


def exp_cap(x):
    a, total = R(1), R(1)
    for k in range(1, 13):
        a *= x*R(1,k)
        total += a
    return total+a*x*R(1,13)*(1-x*R(1,14)).inv()


SCALE = 1000000000000
T0, T1 = sq(R(13,40)), sq(R(163,500))
D, F, H, C = R(17,20), R(251,1000), R(69,1000), R(161,10000)
SIG, RS, EX = R(27,50), R(57736,100000), R(511,500)


def N(m,t):
    return R(m,4) + R(1,96)*t*(m*m-D*m*(1+m*m))


def scalars(t):
    # These are the endpoint-sensitive comparisons from pp. 4-10.
    r = R(4,5)
    need(R(15,2)*t < r, 'tilt range')
    need(36*t < 4 and 3*sq(RS) > 1, 'domain')
    need(R(1,4)+sq(r)*R(1,16) < sq(SIG), 'moment')
    ch = 1+sq(r)*R(1,2)*(1-sq(r)*R(1,12)).inv()
    need(ch < R(11,8) and ch*R(1,24) < R(1,16)
         and ch*R(1,8) < sq(R(5,12)), 'fourth moments')
    need(2*R(3,14) > R(4,96) and D*(96+156*t) < 96, 'deficit')
    need(2*t*25*R(1,96) < R(3,14), 'positive score matrix')
    need(R(1,4)-t*D*R(76,96) > 0, 'near increasing')
    for m in [4,5]:
        need(2*N(m,t) > R(m,4), 'near cost increasing')
    ell = R(5,3)*(1+R(25,8)*t)
    need(R(1,4)+t*R(1,96)*(ell*ell*(4*D).inv()-D) < F, 'far')
    e = (1-R(25,16)*sq(t)).inv()
    need(e < sq(R(101,100)) and e*sq(F)*R(1,4) < C < sq(R(127,1000)), 'cross')
    need(exp_cap(R(25,2)*t) < 4, 'density ratio')
    for m,low in [(4,0),(5,9)]:
        slope = (96*sq(1+low*t*R(1,26))).inv()
        need(low*t < 26 and 2*t*25*R(1,768) < slope, 'slope')
        diag = 25*t*R(127,1000)*R(101,100)*slope*(6*m*SIG+R(5,6))+R(3,4)*C
        need(diag < H, 'self')
    need(r*R(1,4)+e-1 < R(11,50) and e*sq(SIG) < R(3,10), 'z moments')
    need(16+8*R(11,50)+R(3,10) < R(181,10), 'intact')
    for m,k in [(1,16),(5,67)]:
        need(R(101,100)*(R(m,8)+R(50,96)*t*SIG) < R(k,100), 'score')
    return e


COVER = (3,3,0,1,2,0,2,1,1,2,0,2,1,0,3,3)
CUT = {(0,0,0), (2,1,2), (6,1,0), (6,3,1), (7,0,3),
       (8,3,2), (9,0,0), (9,1,1), (13,1,2), (14,0,2)}


def label(edge):
    (a,b,c,d), m = edge
    return (8*(a%2)+4*(b%2)+2*(c%2)+d%2, m, (a//2+b//2+c//2+2*(d//2))%4)


def advance(x,m):
    return x[:m]+((x[m]+1)%8,)+x[m+1:]


def build():
    # Walk positive plaquettes. A physical label is (tail, axis) on the 8^4 torus.
    stars = defaultdict(list)
    for x in product(range(8),repeat=4):
        for a,b in combinations(range(4),2):
            face = [(x,a),(x,b),(advance(x,a),b),(advance(x,b),a)]
            s, = [e for e in face if COVER[label(e)[0]] == e[1]]
            stars[s].append(tuple(u for u in face if u != s))
            for shift in [0,3,5,6]:
                need(sum(COVER[label(e)[0] ^ shift] == e[1] for e in face)==1, 'four covers')
    for a in range(16):
        need(len({COVER[a ^ s] for s in (0,3,5,6)})==4, 'colouring')
    need(len(stars)==4096, 'first count')
    live, groups = {}, defaultdict(list)
    factors, scores = defaultdict(set), defaultdict(Counter)
    direct = defaultdict(lambda:[0,0,0])
    for s, parts in stars.items():
        support = set(sum(parts,()))
        need(len(support)==18 and len(parts)==6, 'disjoint')
        selected = [i for i in support if label(i) in CUT]
        if selected:
            d, = selected
            intact = [p for p in parts if d not in p]
            removed, = [p for p in parts if d in p]
            pair = tuple(e for e in removed if e!=d)
            groups[d].append([p+pair for p in intact])
            factors[d].update(support-{d})
            for i in support-{d}:
                direct[i][2 if i in pair else 1] += 1
                scores[i][d] += 67 if i in pair else 16
            live[s] = intact
        else:
            for i in support:
                direct[i][0] += 1
            factors[s] = support
            live[s] = parts
    need(len(factors)==896 and len(groups)==640 and len(direct)==11648, 'sizes')
    need(set(scores)==set(direct), 'all survivors')
    need(all(len(factors[d])==76 and len(groups[d])==6 for d in groups), 'second support')
    need(all(sum(k)==6 for k in direct.values()), 'six sources')
    row = {i:sum(n*n for n in z.values()) for i,z in scores.items()}
    for i,neighbours in scores.items():
        need(all(i in factors[d] for d in neighbours), 'reciprocal')
    need(sum(len(z) for z in scores.values())==640*76, 'overlap')
    loads = Counter(sum(row[i] for i in factors[d]) for d in groups)
    need(max(row.values())==19602 and loads=={x:128 for x in
         (394911,426984,440908,481584,513903)}, 'row and load')
    census = {}
    for i, (a,b,c) in direct.items():
        record = (a,b,c,row[i])
        need(census.setdefault(label(i),record)==record, 'periodicity')
    need(len(census)==182 and set(Counter(map(label,direct)).values())=={64}, 'types')
    print('OVERLAP|rows=11648|row_max=19602|scale=10000|loads_each_128='+
          ','.join(map(str,sorted(loads))))
    return live,groups,factors,census,max(row.values()),max(loads)


def masks(factors, labels):
    # Each entire residual factor, rather than its Taylor terms, is one resource.
    sources = sorted(set(map(label,factors)))
    need(len(sources)==14, 'resource classes')
    seen = {}
    for f,links in factors.items():
        row = Counter(map(label,links))
        need(seen.setdefault(label(f),row)==row, 'translated resources')
    allowed = {}
    for i in labels:
        column = [seen[k][i] for k in sources]
        if max(column) == 1:
            allowed[i] = sum(1<<j for j,v in enumerate(column) if v)
    need(len(allowed)==170, 'candidates')
    # Enumerate all disjoint subsets. Once no extension is possible the
    # node is terminal, and every subset has just one increasing ordering.
    histogram = Counter()
    best = []
    def visit(index,used,cut):
        histogram[len(cut)] += 1
        if not best or len(cut)>len(best[0]):
            best.clear()
        if not best or len(cut)==len(best[0]):
            best.append(cut)
        for j in range(index,len(items)):
            v, bits = items[j]
            if not bits & used:
                visit(j+1, used|bits, cut+(v,))
    items = sorted(allowed.items())
    visit(0,0,())
    need(max(histogram)==4 and len(best)==5, 'max cuts')
    print('PACK|resources=14|eligible=170|subsets_size_0_to_4='+
          ','.join(str(histogram[i]) for i in range(5)))
    return best


def inspect_cut(cut,factors,census):
    central = defaultdict(set)
    for f,links in factors.items():
        hits = [i for i in links if label(i) in cut]
        need(len(hits)<=1, 'third collision')
        if hits:
            central[hits[0]].update(links)
    need(len(central)==256, 'third count')
    counts = Counter(len(links)-1 for links in central.values())
    need(sum(counts.values())==256, 'support count')
    removed = sum(5*census[k][0]+4*census[k][1] for k in cut)
    return 660-removed, counts


def infinite_support(key):
    a,m,h = key
    point = [(a >> k) & 1 for k in (3,2,1,0)]
    point[0] += 2*h
    i = tuple(point),m
    need(label(i)==key,'representative')
    def step(x,j,n):
        return x[:j]+(x[j]+n,)+x[j+1:]
    def rings(e):
        x,j = e
        for k in range(4):
            if k != j:
                for sign in (-1,1):
                    y = x if sign==1 else step(x,k,-1)
                    yield (step(x,k,sign),j),(y,k),(step(y,j,1),k)
    def sources(e):
        for triple in rings(e):
            s, = [v for v in triple if COVER[label(v)[0]]==v[1]]
            yield s
    def around(s):
        return set(sum(rings(s),()))
    union = set()
    for s in sources(i):
        support = around(s)
        ds = [v for v in support if label(v) in CUT]
        if ds:
            d, = ds
            for other in sources(d):
                union.update(around(other)-{d})
        else:
            union.update(support)
    union.remove(i)
    need(all(max(x[j] for x,m in union)-min(x[j] for x,m in union)<8
             for j in range(4)), 'possible aliasing')
    return len(union)


def make_tables(live,groups,labels):
    index = {k:i for i,k in enumerate(labels)}
    rows = [[[0]*6 for j in labels] for i in labels]
    def add(i,j,slot):
        if i!=j:
            rows[index[label(i)]][index[label(j)]][slot] += 1
    visited = set()
    for s,parts in live.items():
        a=label(s)
        if a in visited:
            continue
        visited.add(a)
        for p,q in product(parts,repeat=2):
            for i,j in product(p,q):
                add(i,j,6-len(parts) if p==q else 2)
    seen=set()
    for d,branches in groups.items():
        if label(d) in seen:
            continue
        seen.add(label(d))
        letters=[(k,r,i) for k,b in enumerate(branches) for r,p in enumerate(b) for i in p]
        for (k,r,i),(l,s,j) in product(letters,repeat=2):
            add(i,j,3 if k==l else 4)
            if (k,r)==(l,s):
                add(i,j,5)
    need(len(visited)==64 and len(seen)==10,'orbits')
    pin=sha256(b''.join(c.to_bytes(4,'little') for row in rows for col in row for c in col))
    need(pin.hexdigest()=='d39223f28ce2efe7460d3100d1472670ace4fae2e4ca4b16677f9056e5a58eca',
         'rank 2 table fingerprint')
    need(sum(row[i][4] for i,row in enumerate(rows))==24,'translated diagonal')
    return rows


def costs(t,record,local):
    a,b,c,r = record
    L=R(250*a+181*b+75*c,480)
    omega=sq(t)*R(1,2)*(L+R(r,10000))
    cap=(1-omega).inv()
    need(cap < EX, 'row density cap')
    factor=cap if local else EX
    terms=[t*RS*R(1,2)*n for n in (N(5,t),N(4,t),F)]
    terms.extend(sq(t)*R(1,3)*n for n in (H,C,25*C))
    return tuple((factor*v).up(SCALE) for v in terms),cap


def multiply(mat,v):
    return [sum(a*b for a,b in zip(row,v)) for row in mat]


def ratios(mat,scale,iterations):
    v=[SCALE]*len(mat)
    for _ in range(iterations):
        v=[x//scale for x in multiply(mat,v)]
    need(min(v)>0, 'positive vector')
    qs=[R(x,scale*w) for x,w in zip(multiply(mat,v),v)]
    return min(qs),max(qs),v


def direct_check(live,groups,W,co,totals):
    # Recheck every physical weighted row by subtracting group sums.
    # Do not visit pairs, or construct a folded matrix.
    cost,weight,score={},{},{}
    for parts in live.values():
        for tr in parts:
            for i in tr:
                cost[i]=co[label(i)]
                weight[i]=W[label(i)]
                score[i]=0
    for b in groups.values():
        for branch in b:
            for p in branch:
                for i in p:
                    if i not in weight:
                        weight[i]=W[label(i)]
                        cost[i]=co[label(i)]
                        score[i]=0
    need(len(weight)==11648,'physical size')
    for parts in live.values():
        total=sum(weight[i] for p in parts for i in p)
        for p in parts:
            own=sum(weight[i] for i in p)
            for i in p:
                score[i]+=cost[i][6-len(parts)]*(own-weight[i])+cost[i][2]*(total-own)
    for b in groups.values():
        mult=[Counter(sum(p,())) for p in b]
        joint=sum(mult,Counter())
        entire=sum(weight[i]*n for i,n in joint.items())
        for words,part in zip(b,mult):
            own=sum(weight[i]*n for i,n in part.items())
            for i,n in part.items():
                local=own-n*weight[i]
                outside=entire-joint[i]*weight[i]-local
                score[i]+=n*(cost[i][3]*local+cost[i][4]*outside)
            for word in words:
                val=sum(weight[i] for i in word)
                for i in word:
                    score[i]+=cost[i][5]*(val-weight[i])
    need(all(n==totals[label(i)] for i,n in score.items()), 'physical rows')


def third(mat,J):
    # For the strict test it suffices to retain the diagonal of the
    # two-step feedback matrix. The feedback is solved in the proof.
    keep=[j for j in range(len(mat)) if j not in J]
    need(all(mat[i][j]==0 for i in J for j in J), 'hidden interaction')
    return [[SCALE*mat[i][j]+sum(mat[i][h]*mat[h][j] for h in J)
             for j in keep] for i in keep]


def do_matrix(beta,live,groups,census,cuts,tables,detail):
    labels=sorted(census)
    t=sq(beta)
    scalars(t)
    sets=[[labels.index(j) for j in cut] for cut in cuts]
    for local in (False,True):
        co,ecaps=zip(*(costs(t,census[k],local) for k in labels))
        mat=[[sum(a*b for a,b in zip(pair,c)) for pair in row] for row,c in zip(tables,co)]
        lo,q,v=ratios(mat,SCALE,19)
        if not local and t.n==T0.n and t.d==T0.d:
            _,original,_=ratios(mat,SCALE,14)
            need(str(original)=='209615401896832063715997/210254477561000000000000','baseline')
        if not local and t>T0:
            need(lo>1,'fixed upper matrix obstruction')
        if local:
            need(q < (R(992,1000) if t<T1 else R(999,1000)), 'row target')
            direct_check(live,groups,dict(zip(labels,v)),dict(zip(labels,co)),
                         dict(zip(labels,multiply(mat,v))))
            if detail:
                for key,weight in zip(labels,v):
                    print('WEIGHT|beta='+str(beta)+'|'+','.join(map(str,key))+'|'+str(weight))
        print('MATRIX|beta='+str(beta)+'|local='+str(int(local))+'|lo='+str(lo)+'|hi='+str(q)
              +'|hi_ceil_1e9='+str(q.up(1000000000))+'|cost_cap='+str(max(ecaps)))
        results=[]
        for J in sets:
            lb,ub,_=ratios(third(mat,J),sq(SCALE),22)
            if local or t<T1:
                need(ub<1,'feedback pass')
            else:
                need(lb>1,'feedback obstruction')
            results.append(str(ub.up(1000000000)))
        print('THIRD|beta='+str(beta)+'|local='+str(int(local))+'|high_ceil_1e9='+
              ','.join(results))
    return q


def variance(beta,q,row,load):
    t=sq(beta)
    coeff=EX*sq(t)*R(row+load,30000)
    a2=scalars(t)*t*R(1,2)
    before=(1-q).inv()
    middle=1+before*(1+coeff)
    full=1+middle*(1+19*a2)
    print('VARIANCE|beta='+str(beta)+'|input_q='+str(q)+'|first='+str(middle)
          +'|full='+str(full)+'|ceiling='+str(full.up(1)))
    return full


def product_poly(a,b):
    out=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j]+=x*y
    return out


def shift_poly(p,s):
    # coefficients of p(s+x)
    return [sum(c*comb(n,i)*power(s,n-i) for n,c in enumerate(p) if n>=i)
            for i in range(len(p))]


def tail_poly(denom):
    # ri = r^3 times the four-term lower bound on 9216 Z(r^2)
    ri=[0]*10
    for k in range(4):
        d=power(4,k)*factorial(k)*factorial(k+1)
        need(9216 % d==0, 'Z scale')
        ri[3+2*k]=9216//d
    p=[121*c for c in product_poly(ri,ri)]
    for j,c in enumerate(product_poly([4,-4,1],[-4,0,1])):
        p[j]-=sq(2*denom*9216)*c
    # For 2 <= r < 3 take r=2+x/(1+x) and clear (1+x)^18.
    near=shift_poly(p,2)
    coeff=[sum(near[k]*comb(18-k,i-k) for k in range(i+1)) for i in range(19)]
    far=shift_poly(p,3)
    need(min(coeff)>0 and min(far)>0, 'polynomial sufficient condition')
    return min(coeff),min(far)


def curvature():
    need(sum(R(power(2,n),factorial(n)) for n in range(7)) > R(22,3), 'exponential')
    need(6*163 < 500*2, 'no negative diagonal in the tested interval')
    a,b=tail_poly(169)
    reject(lambda:tail_poly(180),'polynomial sufficient condition')
    # With y in [0,1], A=1-y/2, complete the square in X in
    # (1-y)(A X^2 - 2 X)+3Xy, before and after subtracting 3(X-2).
    # Check the remaining polynomials after multiplying by 4 A.
    # For X<2 discard nonnegative 3Xy. For X>=2 keep it.
    for k,const,expected in [(2,1,[0,2]),(5,7,[3,11])]:
        rem=[4*const-k*k,k*k-2*const]
        need(rem==expected and min(rem)>=0, 'defect squares')
    print('CURVATURE|single_link_only=YES|tail_lt=1/169|polynomial_minima='
          +str(a)+','+str(b)+'|defect_gradient=2/3|defect_mass=1/3|colours=4')


def base_replay():
    pin='8d493539b858d43a3a55765fd1e81943629e8304c16ffdde114391a8caaf127a'
    path=Path(__file__).resolve().with_name('ym4_rank2.py')
    need(sha256(path.read_bytes()).hexdigest()==pin,'baseline hash')
    for args,digest in [([], '2bf3f4566d2fd61fd28c798e00dec3cae64f0e77c17c64e6af3a7b21b4b08c3e'),
                        (['--weights'],'1a3cece83dfc41fc925df907ce8fa486cd0063eb4fc479c21faaa803cfcbd35a')]:
        for flags in [[],['-O']]:
            p=subprocess.run([sys.executable,'-I','-B',*flags,str(path),*args],
                             check=True,stdout=subprocess.PIPE)
            need(sha256(p.stdout).hexdigest()==digest,'base stdout')
    print('BASE|verified=checker_and_both_modes|ordinary_and_optimized=YES')


def main():
    need(len(set(sys.argv[1:]))==len(sys.argv)-1 and
         set(sys.argv[1:]) <= {'--weights','--base'}, 'use --base and/or --weights')
    if '--base' in sys.argv:
        base_replay()
    live,groups,factors,census,row,load=build()
    labels=sorted(census)
    cuts=masks(factors,labels)
    for n,cut in enumerate(cuts,1):
        val,counts=inspect_cut(cut,factors,census)
        unwrapped=[infinite_support(key) for key in cut]
        need(counts==Counter(x for x in unwrapped for _ in range(64)), 'support mismatch')
        need(val==[586,585,584,586,585][n-1],'direct terms')
        print('CUT|id='+str(n)+'|labels='+' '.join(','.join(map(str,k)) for k in cut)
              +'|supports='+','.join(map(str,unwrapped))+'|leading_pairs='+str(val))
    reject(lambda:inspect_cut(labels,factors,census), 'third collision')
    tables=make_tables(live,groups,labels)
    baseline=R(209615401896832063715997,210254477561000000000000)
    need(variance(R(13,40),baseline,row,load)<803, 'frozen lift')
    for beta,limit in [(R(13,40),274),(R(163,500),1351)]:
        q=do_matrix(beta,live,groups,census,cuts,tables,'--weights' in sys.argv)
        full=variance(beta,q,row,load)
        need(full<limit and full>limit-1, 'lift interval')
    reject(lambda:scalars(sq(R(327,1000))), 'tilt range')
    curvature()
    print('PASS|finite_checks=YES|analytic_inputs=WRITTEN|stochastic_gap=CONDITIONAL'
          '|physical_transfer_and_continuum=OPEN')


if __name__=='__main__':
    main()
