"""Integer replay of the direct third-elimination test, 22 December 2026.

Python 3.10+, standard library only. Run with --weights for witnesses.
The analytic proof is separate. No physical transfer-gap claim.
Basic integer utilities and the torus census are adapted from ym4_followup69.py.
"""
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import combinations, product
from math import gcd, comb, factorial
from functools import lru_cache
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

D,F,H,C = R(845,1000),R(251,1000),R(71,1000),R(161,10000)
RS,SIG,TILT,EX = R(57736,100000),R(535,1000),R(19,25),R(128,125)
MU,V,ROOT = R(1,5),R(3,10),R(11,20)
TARGET = ((6,3,3),(7,3,2),(8,3,0),(9,3,3))


def N(m,t):
    return R(m,4)+t*R(1,96)*(m*m-D*m*(1+m*m))


def scalars(t):
    need(0<t and not 36*t>4 and 3*sq(RS)>1, 'argument range')
    # Check the contracted tilt, including extensions to the closed ball.
    tilt=30*t*(4+50*t*R(1,13)).inv()
    need(4>50*t*R(1,13) and tilt<TILT<R(4,5), 'tilt')
    need(R(1,4)+sq(TILT)*R(1,16)<sq(SIG), 'second moment')
    x=R(4,5)
    ch=1+sq(x)*R(1,2)*(1-sq(x)*R(1,12)).inv()
    need(ch<R(11,8) and ch*R(1,24)<R(1,16) and ch*R(1,8)<sq(R(5,12)), 'moments')
    need(2*R(3,14)>R(4,96) and D*(96+156*t)<96, 'deficit')
    need(2*t*25*R(1,96)<R(3,14) and R(1,4)-t*D*R(76,96)>0, 'near')
    for m in [4,5]:
        need(2*N(m,t)>R(m,4), 'monotone')
    ell=R(5,3)*(1+R(25,8)*t)
    need(R(1,4)+t*R(1,96)*(ell*ell*(4*D).inv()-D)<F, 'far')
    e=(1-R(25,16)*sq(t)).inv()
    need(e<sq(R(101,100)) and e*sq(F)*R(1,4)<C<sq(R(127,1000)), 'mixed')
    osc=50*t*(4+32*t*R(1,13)).inv()
    need(4>48*t*R(1,13) and exp_cap(osc)<4, 'density ratio')
    diagonals=[]
    for m,low in [(4,0),(5,9)]:
        slope=(96*sq(1+low*t*R(1,26))).inv()
        need(low*t<26 and 2*t*25*R(1,768)<slope,'slope')
        diag=25*t*R(127,1000)*R(101,100)*slope*(6*m*SIG+R(5,6))+R(3,4)*C
        need(diag<H, 'same branch')
        diagonals.append(diag)
    need(TILT*R(1,4)+e-1<R(11,50) and e*sq(SIG)<R(3,10), 'hidden moments')
    need(16+8*R(11,50)+R(3,10)<R(181,10), 'intact')
    for m,k in [(1,16),(5,67)]:
        need(R(101,100)*(R(m,8)+R(50,96)*t*SIG)<R(k,100), 'score')
    need((TILT+EX-1)*R(1,4)<MU and EX*sq(SIG)<V<sq(ROOT), 'third moments')
    print('SCALARS|tilt='+str(tilt)+'|osc='+str(osc)+'|H_ceil_1e9='+
          str(max(diagonals).up(1000000000))+'|third_mean='+str(MU)+'|second='+str(V))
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


def multiply(mat,v):
    return [sum(a*b for a,b in zip(row,v)) for row in mat]


def ratios(mat,scale,iterations):
    v=[SCALE]*len(mat)
    for _ in range(iterations):
        v=[x//scale for x in multiply(mat,v)]
    need(min(v)>0, 'positive vector')
    qs=[R(x,scale*w) for x,w in zip(multiply(mat,v),v)]
    return min(qs),max(qs),v


def third(mat,J):
    # For the strict test it suffices to retain the diagonal of the
    # two-step feedback matrix. The feedback is solved in the proof.
    keep=[j for j in range(len(mat)) if j not in J]
    need(all(mat[i][j]==0 for i in J for j in J), 'hidden interaction')
    return [[SCALE*mat[i][j]+sum(mat[i][h]*mat[h][j] for h in J)
             for j in keep] for i in keep]



def counts(live,groups,labels,sets):
    # Fold only after deleting identical physical links.
    ix={k:i for i,k in enumerate(labels)}
    old=make_tables(live,groups,labels)
    def zeros(n):
        return [[[0]*n for k in labels] for j in labels]
    rot=zeros(1)
    direct=[zeros(4) for cut in sets]
    for d in representatives(groups):
        for branch in groups[d]:
            for word in branch:
                for v,w in product(word[:3],word[3:]):
                    i,j=ix[label(v)],ix[label(w)]
                    rot[i][j][0]+=1
                    rot[j][i][0]+=1
    need(sum(c[0] for r in rot for c in r)==3600
         and sum(b[3] for row in old for b in row)==33600,'rotation pairs')
    need(all(b[3]>=5*n[0] for s,w in zip(old,rot) for b,n in zip(s,w)),'rotation debit')
    for cut,matrix in zip(sets,direct):
        for s in representatives(live):
            parts=live[s]
            hits=[e for p in parts for e in p if label(e) in cut]
            if not hits:
                continue
            h,=hits
            for a,b in product(parts,repeat=2):
                if h not in a+b:
                    continue
                for i,j in product(a,b):
                    if i!=j and i!=h and j!=h:
                        slot=6-len(parts)+2*(a!=b)
                        matrix[ix[label(i)]][ix[label(j)]][slot]+=1
        need(all(b[0]>=f[0] and b[1]>=f[1] and b[2]>=f[2]+f[3]
                 for r,s in zip(old,matrix) for b,f in zip(r,s)), 'direct debit')
    return old,rot,direct


def representatives(table):
    seen=set()
    for e in table:
        if label(e) not in seen:
            seen.add(label(e))
            yield e


def cap(t,record):
    a,b,c,r=record
    z=(1-sq(t)*R(1,2)*(R(250*a+181*b+75*c,480)+R(r,10000))).inv()
    need(z<EX, 'local density')
    return z


def costs(t,record):
    co=[t*RS*R(1,2)*x for x in (N(5,t),N(4,t),F)]
    co.extend(sq(t)*R(1,3)*x for x in (H,C,25*C))
    for m in [5,4]:
        co.append((t*m*MU*R(1,4)+4*sq(t)*m*m*V*R(1,96))*R(1,3))
    for m in [5,4]:
        co.append((t*MU*R(1,4)+2*sq(t)*m*(2*V+m*ROOT)*R(1,96))*R(1,3))
    e=cap(t,record)
    return [(e*x).up(SCALE) for x in co]


def assemble(old,rot,coeff,turn):
    ans=[]
    for row,cor,c in zip(old,rot,coeff):
        ans.append([sum(a*b for a,b in zip(pair,c))-5*turn*n[0]*c[3]
                    for pair,n in zip(row,cor)])
    need(min(map(min,ans))>=0, 'positive costs')
    return ans


def marginal(mat,ids,V,co,apply):
    K=third(mat,ids)
    U=[j for j in range(len(mat)) if j not in ids]
    if apply:
        for i,row in zip(U,K):
            c=co[i]
            for k,j in enumerate(U):
                row[k]-=SCALE*sum(n*(c[b]-c[h+6]) for h,(b,n)
                                    in enumerate(zip((0,1,2,2),V[i][j])))
    need(min(map(min,K))>=0,'positive marginal')
    return K


def lifts(mat,ids,labels,loads,hi,t,e,row,load):
    # Use an upper bound for the physical diagonal, allowing translated returns.
    delta={labels[i]:R(sum(mat[i][h]*mat[h][i] for h in ids),sq(SCALE))
           for i in range(len(mat)) if i not in ids}
    need(max(delta.values())<R(1,100), 'feedback')
    A={l:d*(1-d).inv() for l,d in delta.items()}
    a=max(A.values())
    b=max(sum(A[v]*n for v,n in counts.items()) for counts in loads.values())
    k=EX*sq(t)*R(1,30000)
    u=(1-hi).inv()
    B2=1+u*(1+a+b)
    B1=1+B2*(1+k*(row+load))
    B0=1+B1*(1+19*e*t*R(1,2))
    print('LIFT|delta_ceil_1e9='+str(max(delta.values()).up(1000000000))
          +'|a_ceil_1e9='+str(a.up(1000000000))+'|b_ceil_1e9='+str(b.up(1000000000))
          +'|inverse_ceil_1e6='+','.join(str(x.up(1000000)) for x in (u,B2,B1,B0))
          +'|full_inverse_strict_lt='+str(B0.up(1)))
    need(B0<R(B0.up(1)), 'strict')
    return B0


def support_loads(factors,cut):
    central=defaultdict(set)
    for links in factors.values():
        hits=[e for e in links if label(e) in cut]
        if hits:
            h,=hits
            central[h].update(links-{h})
    out={}
    for h,links in central.items():
        n=Counter(map(label,links))
        need(out.setdefault(label(h),n)==n,'neighbour classes')
    need(all(sum(out[h].values())==infinite_support(h) for h in cut), 'unwrapped')
    return out


def solve(beta,labels,census,tables,sets,loads,row,load,weights):
    old,rot,direct=tables
    t=sq(beta)
    e=scalars(t)
    co=[costs(t,census[l]) for l in labels]
    print('ENDPOINT|beta='+str(beta)+'|max_E_ceil_1e9='+
          str(max(cap(t,r) for r in census.values()).up(1000000000)))
    mat=assemble(old,rot,co,1)
    orig=assemble(old,rot,co,0)
    for k,(cut,V) in enumerate(zip(sets,direct),1):
        ids=[labels.index(l) for l in cut]
        K=marginal(mat,ids,V,co,True)
        lo,hi,v=ratios(K,sq(SCALE),22)
        need(hi<R(998,1000), 'all five')
        print('CUT|id='+str(k)+'|hi_ceil_1e9='+str(hi.up(1000000000)))
        if cut==TARGET:
            survivors=[l for l in labels if l not in cut]
            need(hi<R(995,1000),'selected target')
            peaks=[key for key,x,w in zip(survivors,multiply(K,v),v)
                   if x*hi.d==hi.n*sq(SCALE)*w]
            print('WITNESS|links='+str(len(v))+'|peak='+str(hi)+'|type='+str(peaks))
            if weights:
                for key,w in zip(survivors,v):
                    print('WEIGHT|beta='+str(beta)+'|'+','.join(map(str,key))+'|'+str(w))
            full=lifts(mat,ids,labels,loads,hi,t,e,row,load)
            outcomes={(13,40):(936668669,47),(163,500):(943493206,52),
                      (33,100):(971156068,99),(1,3):(994660854,522)}
            ceiling,bound=outcomes[(beta.n,beta.d)]
            need(hi.up(1000000000)==ceiling and hi<R(ceiling,1000000000),'peak value')
            need(bound-1<full and full<bound,'lift interval')
            if beta.n==1 and beta.d==3:
                cases=[(mat,SCALE),(marginal(mat,ids,V,co,False),sq(SCALE)),
                       (marginal(orig,ids,V,co,True),sq(SCALE))]
                lows=[ratios(x,scale,24)[0] for x,scale in cases]
                need(lows[0]>R(102,100) and min(lows)>1,'ablation')
                print('ABLATE|floor_1e9_rank2_inherited_no_rotation='+
                      ','.join(str(q.n*1000000000//q.d) for q in lows))
            active=(mat,co,v,hi,K)
    return active


def physical_check(live,groups,labels,result):
    # An unfolded product on every physical link of the ordinary period.
    # Sum words, then branches, without materializing any ordered-pair list.
    mat,co,v,hi,K=result
    weight=dict(zip((k for k in labels if k not in TARGET),v))
    co=dict(zip(labels,co))
    cost={i:co[label(i)] for parts in live.values() for tr in parts for i in tr}
    for branches in groups.values():
        for b in branches:
            for i in b[0][3:]:
                cost[i]=co[label(i)]
    need(len(cost)==11648,'physical link count')
    def act(W,improve):
        out=dict.fromkeys(cost,0)
        for parts in live.values():
            slot=6-len(parts)
            total=sum(W[i] for tr in parts for i in tr)
            affected=[p for p in parts if any(label(i) in TARGET for i in p)] if improve else []
            zsum=sum(W[i] for p in affected for i in p)
            for tr in parts:
                own=sum(W[i] for i in tr)
                for i in tr:
                    c=cost[i]
                    if tr in affected and label(i) not in TARGET:
                        out[i]+=c[6+slot]*(own-W[i])+c[8+slot]*(total-own)
                    else:
                        out[i]+=c[slot]*(own-W[i])+c[2]*(total-own)
                        if tr not in affected:
                            out[i]+=(c[8+slot]-c[2])*zsum
        for branches in groups.values():
            letters=[Counter(sum(b,())) for b in branches]
            mult=sum(letters,Counter())
            total=sum(n*W[i] for i,n in mult.items())
            for b,numbers in zip(branches,letters):
                comps=b[0][3:]
                raw=sum(W[i] for w in b for i in w[:3])
                pair=sum(W[i] for i in comps)
                outside=total-raw-5*pair
                for i,n in numbers.items():
                    c=cost[i]
                    out[i]+=c[4]*n*(outside-(mult[i]-n)*W[i])
                    if i in comps:
                        out[i]+=25*c[3]*(pair-W[i])+c[5]*(raw+5*(pair-W[i]))
                    else:
                        out[i]+=c[3]*(raw-W[i])
                for w in b:
                    own=sum(W[i] for i in w)
                    for i in w[:3]:
                        out[i]+=cost[i][5]*(own-W[i])
        return out
    W={e:weight.get(label(e),0) for e in cost}
    first=act(W,True)
    folded=multiply(mat,[weight.get(x,0) for x in labels])
    hidden=dict(zip(labels,folded))
    need(all(first[e]==hidden[label(e)] for e in cost if not W[e]),'hidden rates')
    second=act({e:0 if W[e] else first[e] for e in cost},False)
    target=dict(zip(weight,multiply(K,v)))
    need(all(SCALE*first[e]+second[e]==target[label(e)] for e in cost if W[e]),
         'unfolded comparison')
    need(all(0<weight[i] and hi.n*sq(SCALE)*weight[i]>=target[i]*hi.d for i in weight),
         'positive weights')
    print('PHYSICAL|new_hidden=256|survivors=11392|mismatches=0')


def unwrapped_check(tables,labels,sets,census):
    # Generate an independent unwrapped neighbourhood about each receiving
    # link. No use of the torus stars, words, or folded multiplicities here.
    def move(x,j,offset):
        return x[:j]+(x[j]+offset,)+x[j+1:]
    @lru_cache(None)
    def rings(e):
        x,m=e
        faces=[]
        for n in range(4):
            if n!=m:
                for u in [-1,1]:
                    y=x if u==1 else move(x,n,-1)
                    faces.append(((move(x,n,u),m),(y,n),(move(y,m,1),n)))
        return faces
    @lru_cache(None)
    def sources(e):
        star=[]
        for tr in rings(e):
            f,=[v for v in tr if v[1]==COVER[label(v)[0]]]
            star.append(f)
        return star
    def rep(k):
        a,m,h=k
        x=tuple((a>>j)&1 for j in (3,2,1,0))
        return move(x,0,2*h),m
    def role(triples,d):
        hidden,=[tr for tr in triples if d in tr]
        out={e:0 for e in hidden if e!=d}
        for k,tr in enumerate(triples,1):
            if tr!=hidden:
                out.update(dict.fromkeys(tr,k))
        return out
    ix={v:k for k,v in enumerate(labels)}
    old,rot,alts=tables
    for k,key in enumerate(labels):
        i=rep(key)
        need(label(i)==key,'representative')
        base=[[0]*6 for j in labels]
        adjust=[0 for j in labels]
        variants=[[[0]*4 for j in labels] for cut in sets]
        scores=Counter()
        record=[0,0,0]
        for s in sources(i):
            parts=rings(s)
            ds=[v for tr in parts for v in tr if label(v) in CUT]
            if ds:
                d,=ds
                broken=role(parts,d)[i]==0
                scores[d]+=67 if broken else 16
                record[2 if broken else 1]+=1
                if broken:
                    continue
                parts=[tr for tr in parts if d not in tr]
            else:
                record[0]+=1
            own,=[tr for tr in parts if i in tr]
            for tr in parts:
                for j in tr:
                    if j==i:
                        continue
                    index=ix[label(j)]
                    base[index][2 if j not in own else int(bool(ds))]+=1
                    for cut,VV in zip(sets,variants):
                        if key in cut or label(j) in cut:
                            continue
                        if any(label(v) in cut for v in own+tr):
                            VV[index][int(bool(ds))+2*int(j not in own)]+=1
        need(tuple(record)+(sum(s*s for s in scores.values()),)==census[key],'independent stars')
        for d in scores:
            branches=[role(rings(g),d) for g in sources(d)]
            for p in branches:
                if i not in p:
                    continue
                for u in branches:
                    for j in u:
                        if i==j:
                            continue
                        index=ix[label(j)]
                        n=(5 if not p[i] else 1)*(5 if not u[j] else 1)
                        base[index][3 if p is u else 4]+=n
                        if p is u:
                            if not p[i] or not u[j] or p[i]==u[j]:
                                base[index][5]+=5 if not p[i] and not u[j] else 1
                            if bool(p[i])!=bool(u[j]):
                                adjust[index]+=1
        need(base==old[k] and adjust==[x[0] for x in rot[k]],'unwrapped residual')
        need(all(U==V[k] for U,V in zip(variants,alts)),'unwrapped direct')
    print('UNWRAPPED|rows=182|slots=27|cuts=5|mismatches=0')


def main():
    need(sys.argv[1:] in ([],['--weights']), 'use --weights or no arguments')
    live,groups,factors,census,row,load=build()
    labels=sorted(census)
    sets=masks(factors,labels)
    need(sets[2]==TARGET,'designated cut')
    for cut in sets:
        inspect_cut(cut,factors,census)
    loads=support_loads(factors,TARGET)
    tables=counts(live,groups,labels,sets)
    counts_by_slot=[sum(z[h] for s in tables[2][2] for z in s) for h in range(4)]
    need(counts_by_slot==[8,28,240,672],'selected contacts')
    print('DIRECT|rotation_pairs=3600|remaining_H=15600|slots='+str(counts_by_slot)
          +'|unwrapped='+','.join(str(infinite_support(k)) for k in TARGET))
    unwrapped_check(tables,labels,sets,census)
    for beta in (R(13,40),R(163,500),R(33,100),R(1,3)):
        result=solve(beta,labels,census,tables,sets,loads,row,load,'--weights' in sys.argv)
        physical_check(live,groups,labels,result)
    print('PASS|integer_checks=YES|analytic_proof=WRITTEN|heat_bath_gap=CONDITIONAL'
          '|physical_gap=OPEN|continuum=OPEN')


if __name__=='__main__':
    main()
