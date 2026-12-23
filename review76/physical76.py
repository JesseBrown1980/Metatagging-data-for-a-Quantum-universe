"""Physical replay on 12^4. Read the positive vectors only.
No import of the constructor. Build dual trees, assign faces by peeling,
accumulate all signed rows using sums on physical factor supports.
"""
from itertools import product,combinations
from collections import Counter,defaultdict
from pathlib import Path

AX=range(4)
PL=tuple(combinations(AX,2))
def check(t,m):
    if not t: raise ValueError(m)
def step(x,a,n=1,L=12):return x[:a]+((x[a]+n)%L,)+x[a+1:]
def center(x):return tuple(((r+1)//3)%4 for r in x)
def sides(x,i,j,L=12):return ((x,i),(x,j),(step(x,i,1,L),j),(step(x,j,1,L),i))
def tag(X,t):return tuple(i%2 for i in X)+t
def read(m):
    W=defaultdict(dict)
    fn=Path(__file__).with_name("cells76-weights.hbp")
    for row in fn.read_text().splitlines():
        if not row.startswith("W|%d|"%m):continue
        _,_,axis,a,b,key,w=row.split("|")
        w=int(w)
        bucket=W[(int(axis),int(a),int(b))]
        label=tuple(map(int,key.split(",")))
        check(label not in bucket and w>0,"weight")
        bucket[label]=w
    check(set(W)=={(3,1,1)}|{(i,a,b) for i in AX for a,b in ((3,2),(2,3))},"weights incomplete")
    return W

def physical(m,d):
    sites=list(product(range(12),repeat=4))
    roots=list(product(range(4),repeat=4))
    allowed=[(0,0,0,0),(1,1,1,1)] if m==1 else [(0,0,0,0),(1,1,0,0),(0,1,1,1),(1,0,1,1)]
    blocks={X for X in roots if tag(X,()) in allowed}
    byname={}
    def make(X,*k):return byname.setdefault((X,k),len(byname))
    solved={}
    for x in sites:
        t=[i for i in AX if x[i]%3!=0]
        if t:
            i=t[0]
            e=(x,i) if x[i]%3==2 else (step(x,i,-1),i)
            check(e not in solved,"forest")
            solved[e]=(frozenset(),())
    check(len(solved)==80*len(roots),"forest size")
    inside=set()
    for x in sites:
        X=center(x)
        if X not in blocks:continue
        for i in AX:
            if center(step(x,i))==X:solved.setdefault((x,i),(frozenset({make(X,1)}),()))
        for i,j in PL:
            if center(step(x,i))==center(step(x,j))==X:inside.add((x,i,j))
    check(len(inside)==216*len(blocks),"full cells")
    known=set()
    factors=[]
    scale=1000000000*d*d
    dist=Counter()
    for X in roots:
        v=tuple(3*r for r in X)
        for i,j in PL:
            rim=set()
            for Y,k in sides(X,i,j,4):
                e=(step(tuple(3*r for r in Y),k),k)
                num=make(Y,0,k)
                rim.add(num)
                check(solved.setdefault(e,(frozenset({num}),()))==(frozenset({num}),()),"coarse")
            adj=defaultdict(list)
            active=set()
            pinned=set()
            for a,b in product(range(3),repeat=2):
                x=step(step(v,i,a),j,b)
                p=(x,i,j)
                known.add(p)
                if p in inside:
                    pinned.add(make(center(x),1))
                    check(a!=1 and b!=1,"full corner")
                else:
                    active.add(p)
                    for e in sides(x,i,j):
                        if e not in solved:adj[e].append(p)
            area=len(active)
            check(7<=area<=9 and len(pinned)==9-area,"panel area")
            dist[area]+=1
            # Every unfixed panel edge must be a dual tree edge.
            check(len(adj)==area-1,"dual size")
            stack=[next(iter(active))]
            seen=set(stack)
            for p in stack:
                for e in sides(*p):
                    if e in adj:
                        check(len(adj[e])==2,"dual edge")
                        for t in adj[e]:
                            if t not in seen:seen.add(t);stack.append(t)
            check(seen==active,"dual connected")
            inner=frozenset(rim|pinned|{make(X,2,i,j)})
            for e in adj:solved[e]=(inner,())
            factors.append((tuple(rim|pinned),(),scale//1000*{9:9,8:18,7:35}[area]))
    left=[]
    small=[]
    for x in sites:
        for i,j in PL:
            if (x,i,j) in known or (x,i,j) in inside:continue
            # Reconstruct the old tree of faces from the least nonzero
            # coordinate eligible to move toward the center.
            candidates=[r for r in AX if (r in (i,j) and center(x)==center(step(x,r))) or
                        (r not in (i,j) and x[r]%3!=0)]
            check(candidates,"face without candidates")
            (left if min(candidates) in (i,j) else small).append(sides(x,i,j))
    check(len(small)==16*(3680 if m==1 else 3520),"weak faces")
    def expand(seq):
        P=set()
        L=[]
        for e in seq:
            row,letters=solved[e]
            P.update(row)
            L.extend(letters)
        return frozenset(P),tuple(L)
    steps=[]
    while left:
        rest=[]
        batch={}
        for row in left:
            missing=[e for e in row if e not in solved]
            check(missing,"extra face")
            if len(missing)>1:
                rest.append(row)
            else:
                e=missing[0]
                x,i=e
                check(e not in batch,"assignment clash")
                P,L=expand(v for v in row if v!=e)
                batch[e]=(P,L+(make(center(x),3,*(v%3 for v in x),i),))
        check(batch,"never solves")
        steps.append(len(batch))
        left=rest
        solved.update(batch)
    check(len(solved)==82944,"link count")
    degrees=Counter()
    residual=[]
    for row in small:
        P,L=expand(row)
        counts=Counter(L)
        degrees.update(counts.keys())
        residual.append((tuple(P),tuple(counts),sum(v==1 for v in counts.values())))
    del solved,small
    check(max(degrees.values())==23,"degree")
    coeff={}
    for P,L,n in residual:
        if n not in coeff:
            a=1000000000
            b=1
            for i in range(n):a*=317;b*=625
            coeff[n]=(a+b-1)//b
        cap=sum(degrees[i] for i in L)
        factors.append((P,L,min(scale//d,coeff[n]*d+cap*1000000000)))
    names=list(byname.keys())
    check(len(names)==16*(3010 if m==1 else 2788),"reference count")
    print("LINKS|case=%d|links=82944|solved=%s|dual_trees=%d,%d,%d|references=%d"%
          (m,",".join(map(str,steps)),dist[9],dist[8],dist[7],len(names)),flush=True)
    return names,factors,scale

def main():
    for m,d in ((1,1600),(2,3500)):
        weights=read(m)
        names,factors,scale=physical(m,d)
        labels=[tag(*a) for a in names]
        mx=0
        for (ax,p,q),ws in sorted(weights.items()):
            check(set(ws)==set(labels),"weight keys")
            w=[ws[k] for k in labels]
            pos=[x[ax] for x,t in names]
            y=[0]*len(names)
            for P,L,cost in factors:
                anchors={pos[i] for i in P+L}
                start=next(a for a in anchors if (a-1)%4 not in anchors)
                check(anchors<={start,(start+1)%4},"signed wrap")
                vp=sum(w[i]*(q if pos[i]==start else p) for i in P)
                vl=sum(w[i]*(q if pos[i]==start else p) for i in L)
                cp=cost*vp+(scale//d)*vl
                cl=scale//d*(vp+vl)
                for i in P:y[i]+=(p if pos[i]==start else q)*cp-p*q*cost*w[i]
                for i in L:y[i]+=(p if pos[i]==start else q)*cl-p*q*(scale//d)*w[i]
            eq={}
            for i,a in enumerate(y):
                den=scale*w[i]*p*q
                check(100*a<(97 if m==1 else 99)*den,"physical price")
                check(eq.setdefault(labels[i],a)==a,"period")
                mx=max(mx,(a*1000000000000+den-1)//den)
        check(mx==(955522993894 if m==1 else 970504688817),"maximum")
        print("PASS|case=%d|physical_rows=%d|ceil_1e12=%d|mismatches=0"%(m,len(names)*len(weights),mx),flush=True)
if __name__=="__main__":main()
