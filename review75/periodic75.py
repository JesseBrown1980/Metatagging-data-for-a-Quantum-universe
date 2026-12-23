"""Exact row certificates for one periodic SU(2) decimation.
Theorem assumptions and the distinction from homogeneous beta are in the note.
Run with --weights to print every positive integer vector.
"""
from collections import Counter
from itertools import product, combinations, permutations
import sys

AXES = range(4)
PLANES = tuple(combinations(AXES,2))
ZERO = (0,0,0,0)
POINTS = tuple(product(range(3),repeat=4))
EDGES = tuple((x,i) for x in POINTS for i in AXES)
FACES = tuple((x,i,j) for x in POINTS for i,j in PLANES)
UNIT = 1000000000000


def need(ok, msg):
    if not ok:
        raise ValueError(msg)


def power(a,n):
    y=1
    for _ in range(n):
        y*=a
    return y


def up(x,d):
    return -((-x)//d)


def check_disk():
    # At beta=5/2 the Bessel series for I_m has leading factor
    # (5/4)^m / m!, with term ratio 25/(16*k*(m+k)).
    # Multiply by a common denominator at k=24.
    N=24
    fac=[1]
    for k in range(1,N+3):
        fac.append(k*fac[-1])
    den=power(4,2*N+2)*fac[N]*fac[N+2]
    sums=[]
    for m in (1,2):
        value=0
        for k in range(N+1):
            d=power(4,2*k+m)*fac[k]*fac[k+m]
            need(den%d==0,"common denominator")
            last=power(5,2*k+m)*(den//d)
            value+=last
        if m==1:
            need(last*1000<value and 16*(N+1)*(N+2)>50,"I1 lower tail control")
        sums.append(value)
    # The neglected I2 tail is smaller than its last included term.
    need(16*(N+1)*(N+3)>50,"tail")
    need(625*(sums[1]+last)<317*sums[0],"kappa1 below 317/625")
    # Sum (r+1)^2 kappa_r^9 using kappa2 <= kappa1*5/12.
    # From r=2 on, each next term costs at most (4/3)^2*(5/16)^9.
    an,ad=4*power(317,9),power(625,9)
    bn,bd=9*power(317*5,9),power(625*12,9)
    cn,cd=16*power(5,9),9*power(16,9)
    top=an*bd*(cd-cn)+ad*bn*cd
    bot=ad*bd*(cd-cn)
    need(bot>0 and 1000*top<9*bot,"disk upper")
    need(4*power(sums[1],4)*1000>9*power(sums[0]+sums[0]//1000,4),
         "side two control")
    print("DISK|beta=5/2|area=9|uniform_deviation_ceil_1e12=%d|cap=9/1000"%up(UNIT*top,bot))


def step(x,i,amount=1):
    return tuple(v+amount*(j==i) for j,v in enumerate(x))


def edges(p):
    x,i,j=p
    return ((x,i),(step(x,i),j),(step(x,j),i),(x,j))


def residue(e):
    return (tuple(k%3 for k in e[0]),)+e[1:]


def across(e):
    return tuple(k for k in AXES if k not in e[1:] and e[0][k]%3)


def forest(e):
    x,i=e
    return x[i]%3!=1 and all(x[k]%3==0 for k in range(i))


def panel(i,j):
    return {(ZERO,i),(step(ZERO,i),j),(step(ZERO,j),i),(ZERO,j)}


def stage(e):
    nonzero=across(e)
    if forest(e) or len(nonzero)<2:
        return 0
    return 2*len(nonzero)+int(e[1]<min(nonzero))


def chosen_face(e):
    x,i=e
    j=min(across(e))
    return (x if x[j]==2 else step(x,j,-1),min(i,j),max(i,j))


def image(p,mask):
    x,i,j=p
    y=tuple((-x[k]-int(k==i or k==j))%3 if mask[k] else x[k] for k in AXES)
    return y,i,j


def geometry():
    parent=set()
    for x in POINTS:
        if x!=ZERO:
            i=next(k for k in AXES if x[k])
            origin=x if x[i]==2 else step(x,i,-1)
            parent.add((origin,i))
    need(parent=={e for e in EDGES if forest(e)} and len(parent)==80,"forest")
    base={p for p in FACES if not across(p)}
    covered={residue(e) for p in base for e in edges(p)}
    need(covered=={e for e in EDGES if len(across(e))<2},"skeleton")
    need(len(base)==54 and len(covered)==84 and len(covered-parent)==52,"skeleton size")
    # Count middle link and panel seeds separately. Coordinates are
    # (coarse anchor, direction) or (anchor, i, j) or (anchor, x0,x1,x2,x3,i).
    local={}
    for e in covered|parent:
        x,i=e
        if e in parent:
            local[e]=set()
        elif not across(e):
            local[e]={(ZERO,i)}
        else:
            j,=across(e)
            local[e]=panel(i,j)|{(ZERO,min(i,j),max(i,j))}

    def lookup(e):
        shift=tuple(k//3 for k in e[0])
        return {(tuple(a+b for a,b in zip(seed[0],shift)),)+seed[1:]
                for seed in local[residue(e)]}

    strong=set(base)
    layers=[]
    for rank in (4,5,6,7):
        additions=[e for e in EDGES if stage(e)==rank]
        layers.append(len(additions))
        for e in additions:
            p=chosen_face(e)
            need(p in FACES and p not in strong and e in edges(p),"assignment")
            other=[v for v in edges(p) if v!=e]
            need(all(stage(v)<rank for v in other),"triangularity")
            local[e]=set.union(*(lookup(v) for v in other))|{(ZERO,)+e[0]+(e[1],)}
            strong.add(p)
    need(layers==[96,16,72,8] and len(local)==324 and len(strong)==246,"rank counts")
    weak=set(FACES)-strong
    for mask in product((0,1),repeat=4):
        need({image(p,mask) for p in strong}==strong,"reflections")
    support={p:set.union(*(lookup(e) for e in edges(p))) for p in weak}
    for row in support.values():
        for i in AXES:
            need(max(a[0][i] for a in row)-min(a[0][i] for a in row)<=1,"span")
    shapes=Counter(p[1:] for p in strong)
    need([shapes[k] for k in PLANES]==[73,61,57,25,21,9],"orientation counts")
    print("GEOMETRY|links=324|forest=80|panels=6|layers=96,16,72,8|strong=246|weak=240")
    print("PLANES|order=01,02,03,12,13,23|strong=73,61,57,25,21,9|each_total=81|reflections=16")
    return strong,support


def stencil(sets):
    total=Counter()
    for row in sets:
        for u,v in permutations(row,2):
            delta=tuple(b-a for a,b in zip(u[0],v[0]))
            total[u[1:],v[1:],delta]+=1
    for (i,j,d),a in total.items():
        need(total[j,i,tuple(-k for k in d)]==a,"opposite occurrence")
    return total


def solve(primary,cross,keys,axis,p,q,den,print_vector=False):
    idx={k:j for j,k in enumerate(keys)}
    folded=Counter()
    for terms,price in ((primary,9*den),(cross,1000)):
        for (u,v,d),a in terms.items():
            z=d[axis]
            folded[idx[u],idx[v]]+=price*a*(q*q if z<0 else p*q if z==0 else p*p)
    n=len(keys)
    rows=[[] for _ in keys]
    for (i,j),c in folded.items():
        rows[i].append((j,c))
    divisor=1000*den*p*q
    weights=[UNIT]*n
    for k in range(21):
        result=[sum(weights[j]*v for j,v in row) for row in rows]
        if k<20:
            largest=max(result)
            weights=[v*UNIT//largest for v in result]
    need(min(weights)>0,"positive witness")
    lo=min(a*UNIT//(divisor*w) for a,w in zip(result,weights))
    hi=max(up(a*UNIT,divisor*w) for a,w in zip(result,weights))
    label="gamma=1/%d|axis=%d|z=%d/%d"%(den,axis,p,q)
    print("ROW|%s|min_floor_1e12=%d|max_ceil_1e12=%d"%(label,lo,hi))
    if print_vector:
        for key,w in zip(keys,weights):
            print("WEIGHT|%s|%s|%d"%(label,','.join(map(str,key)),w))
    return lo,hi,dict(zip(keys,weights))


def main():
    need(sys.argv[1:] in ([],["--weights"]),"arguments")
    check_disk()
    _,sets=geometry()
    a=stencil([panel(i,j) for i,j in PLANES])
    b=stencil(sets.values())
    keys=sorted({i for i,j,d in b}|{i for i,j,d in a})
    need(len(keys)==202 and sum(a.values())==72,"types")
    need(sum(b.values())==sum(len(s)*(len(s)-1) for s in sets.values()),"counts")
    print("STENCIL|types=202|base_occurrences=72|weak_occurrences=%d|weak_slots=%d"%
          (sum(b.values()),len(b)))
    show=len(sys.argv)>1
    need(solve(a,b,keys,3,1,1,5000,show)[1]<965*UNIT//1000,"untilted")
    for axis in AXES:
        for p,q in ((3,2),(2,3)):
            need(solve(a,b,keys,axis,p,q,5000,show)[1]<985*UNIT//1000,"tilted")
    for p,q,den in ((1,1,4000),(2,1,5000)):
        need(solve(a,b,keys,3,p,q,den)[0]>UNIT,"negative control")
    print("PASS|positive_vectors=9|controls=2|uniform_beta_5_2=OPEN|continuum=OPEN")


if __name__=="__main__":
    main()
