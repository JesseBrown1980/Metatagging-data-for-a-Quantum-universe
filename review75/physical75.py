"""Check every row on the actual 9^4 torus. Reads the positive vectors only.
Classifies strong plaquettes by coordinates and reconstructs all dependencies
by eliminating faces with one missing physical edge. No geometry imports.
"""
from collections import Counter,defaultdict
from itertools import combinations,product
from pathlib import Path

def need(ok,msg):
    if not ok:
        raise ArithmeticError(msg)


def move(x,i,d=1,L=9):
    return x[:i]+((x[i]+d)%L,)+x[i+1:]


def perimeter(x,i,j,L):
    return ((x,i),(x,j),(move(x,i,1,L),j),(move(x,j,1,L),i))


def build():
    axes=range(4)
    sites=list(product(range(9),repeat=4))
    planes=list(combinations(axes,2))
    solved={}
    for x in sites:
        nonzero=[i for i in axes if x[i]%3]
        if nonzero:
            i=nonzero[0]
            edge=(x,i) if x[i]%3==2 else (move(x,i,-1),i)
            need(edge not in solved,"repeat tree edge")
            solved[edge]=frozenset()
    need(len(solved)==6480,"forest")
    tiles=[]
    known=set()
    for X in product(range(3),repeat=4):
        start=tuple(3*t for t in X)
        for i,j in planes:
            rim={(y,(k,)) for y,k in perimeter(X,i,j,3)}
            tiles.append(rim)
            inside=rim|{(X,(i,j))}
            for a,b in product(range(3),repeat=2):
                x=move(move(start,i,a),j,b)
                known.add((x,i,j))
                for e in perimeter(x,i,j,9):
                    if e in solved and not solved[e]:
                        continue
                    u,k=e
                    l=i if k==j else j
                    if u[l]%3==0:
                        v={(tuple(z//3 for z in u),(k,))}
                    else:
                        v=inside
                    need(solved.setdefault(e,v)==v,"shared panel edge")
    strong=[]
    weak=[]
    for x in sites:
        for i,j in planes:
            if (x,i,j) in known:
                continue
            k=min(l for l in axes if l!=i and l!=j and x[l]%3!=0)
            live=(i<k and x[i]%3!=1) or (j<k and x[i]%3==1 and x[j]%3!=1)
            (strong if live else weak).append(perimeter(x,i,j,9))
    need((len(known),len(strong),len(weak))==(4374,15552,19440),"physical faces")
    batches=[]
    while strong:
        ready={}
        left=[]
        for row in strong:
            missing=[e for e in row if e not in solved]
            need(missing,"redundant strong face")
            if len(missing)>1:
                left.append(row)
                continue
            e=missing[0]
            u,i=e
            s={(tuple(z//3 for z in u),tuple(z%3 for z in u)+(i,))}
            for v in row:
                if v!=e:
                    s.update(solved[v])
            need(e not in ready,"two solutions")
            ready[e]=s
        need(ready,"stuck")
        batches.append(len(ready))
        solved.update(ready)
        strong=left
    need(len(solved)==26244,"all physical links")
    rows=[set().union(*(solved[e] for e in row)) for row in weak]
    variables=set().union(*rows)
    need(len(variables)==16362,"202 variables in each of 81 cells")
    print("TORUS|L=9|links=26244|large_beta_faces=19926|small_beta_faces=19440|solved_layers="+
          ",".join(map(str,batches)))
    return tiles,rows,variables


def load_weights():
    vectors=defaultdict(dict)
    path=Path(__file__).with_name("periodic75-weights.hbp")
    for line in path.read_text().splitlines():
        if not line.startswith("WEIGHT|"):
            continue
        _,g,a,z,t,w=line.split("|")
        need(g=="gamma=1/5000","parameter")
        p,q=map(int,z[2:].split("/"))
        v=vectors[int(a[5:]),p,q]
        k=tuple(map(int,t.split(",")))
        need(k not in v and int(w)>0,"positive vector")
        v[k]=int(w)
    need(set(vectors)=={(3,1,1)}|{(i,p,q) for i in range(4) for p,q in ((2,3),(3,2))},"tilts")
    return vectors


def main():
    tiles,rows,variables=build()
    expected={key for _,key in variables}
    width=0
    checked=0
    for (axis,p,q),v in sorted(load_weights().items()):
        need(set(v)==expected and len(v)==202,"weights")
        out=Counter()
        for factors,price in ((tiles,45),(rows,1)):
            for obs in factors:
                anchors={X[axis] for X,k in obs}
                need(len(anchors)<=2,"signed lift")
                start=next(x for x in anchors if (x-1)%3 not in anchors)
                total=0
                for X,k in obs:
                    total+=v[k]*(q if X[axis]==start else p)
                for X,k in obs:
                    out[X,k]+=price*(total*(p if X[axis]==start else q)-p*q*v[k])
        need(set(out)==variables,"row support")
        maxima={}
        for (X,k),value in out.items():
            need(maxima.setdefault(k,value)==value,"row translations")
            den=5000*p*q*v[k]
            need(1000*value < (965 if p==q else 985)*den,"physical row threshold")
            width=max(width,-((-value*1000000000000)//den))
            checked+=1
    need(checked==147258 and width==984100014705,"physical maxima")
    print("PASS|vectors=9|physical_rows=%d|peak_ceil_1e12=%d|mismatches=0"%(checked,width))


if __name__=="__main__":
    main()
