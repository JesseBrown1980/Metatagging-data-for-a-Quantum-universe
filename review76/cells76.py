"""Periodic extension of the ternary reference law. Integer geometry and comparison."""
from collections import Counter
from functools import lru_cache
from itertools import product,combinations

axes=range(4)
planes=tuple(combinations(axes,2))
centers=tuple(product(range(2),repeat=4))
fines=tuple(product((-1,0,1),repeat=4))
def require(t,msg):
    if not t: raise ArithmeticError(msg)

def shift(x,i,n=1):
    return x[:i]+(x[i]+n,)+x[i+1:]

def home(x):return tuple((a+1)//3 for a in x)
def parity(x):return tuple(t%2 for t in x)
MODE=1
def full(X):
    x,y,z,t=parity(X)
    if MODE==1: return x==y==z==t
    if MODE==2: return (x+y+z)%2==0 and z==t
    return False
def cut(p):return sum(p[0][i]%3==1 for i in p[1:])
def other(p):return tuple(k for k in axes if k not in p[1:] and p[0][k]%3)
def tree(e):
    x,i=e
    return x[i]%3!=1 and all(x[k]%3==0 for k in range(i))
def ring(p):
    x,i,j=p
    return (x,i),(shift(x,i),j),(shift(x,j),i),(x,j)

def base(p):
    x,i,j=p
    o=other(p)
    return not o or ((i<o[0] and x[i]%3!=1) or
                     (j<o[0] and x[i]%3==1 and x[j]%3!=1))
def strong(p):
    return base(p) or (not cut(p) and full(home(p[0])))

def border(X,i,j):
    V={X,shift(X,i),shift(X,j),shift(shift(X,i),j)}
    return {(X,0,i),(shift(X,i),0,j),(shift(X,j),0,i),(X,0,j)}|{(Y,1) for Y in V if full(Y)}
def build():
    @lru_cache(None)
    def support(e):
        x,i=e
        X=home(x)
        if tree(e):return frozenset(),()
        if full(X) and not cut(e):return frozenset({(X,1)}),()
        o=other(e)
        if not o:return frozenset({(X,0,i)}),()
        if len(o)==1:
            i,j=sorted((i,o[0]))
            Y=tuple(a//3 for a in x)
            return frozenset(border(Y,i,j)|{(Y,2,i,j)}),()
        j=o[0]
        y=shift(x,j,-1) if x[j]%3==1 else x
        p=(y,min(i,j),max(i,j))
        require(e in ring(p) and base(p),"fresh assignment")
        P,L=word(f for f in ring(p) if f!=e)
        name=(X,3)+tuple(a%3 for a in x)+(i,)
        return P,L+(name,)
    def word(E):
        V=[support(e) for e in E]
        return frozenset().union(*(a for a,b in V)),tuple(k for a,b in V for k in b)
    tiles=[]
    residual=[]
    for X in centers:
        for i,j in planes:
            tiles.append(border(X,i,j))
        for a in fines:
            x=tuple(3*b+c for b,c in zip(X,a))
            for i,j in planes:
                p=(x,i,j)
                if not strong(p):
                    P,L=word(ring(p))
                    n=sum(v==1 for v in Counter(L).values())
                    if P:
                        residual.append((P,set(L),n))
                    else:
                        residual.append((set(),set(L),n))
    return tiles,residual
def kind(t):return (parity(t[0]),)+t[1:]

import sys

U=1000000000000
T=1000000000
def power(a,n):
    v=1
    for _ in range(n): v*=a
    return v
def up(n,d):return (n+d-1)//d

def disk():
    # I_m(5/2) = sum (5/4)^(2j+m)/(j!(j+m)!)
    f=[1]
    for j in range(1,27): f.append(j*f[-1])
    den=power(4,50)*f[24]*f[26]
    sums=[]
    for m in (1,2):
        val=0
        for j in range(25):
            s=2*j+m
            h=power(4,s)*f[j]*f[j+m]
            require(den%h==0,"Bessel denominator")
            last=power(5,s)*(den//h)
            val+=last
        sums.append(val)
    require(2*25<16*25*27 and 625*(sums[1]+last)<317*sums[0],"one-link bound")
    for d,c in enumerate((9,18,35)):
        n=9-d
        a,b=4*power(317,n),power(625,n)
        h,k=9*power(317*5,n),power(625*12,n)
        r,s=16*power(5,n),9*power(16,n)
        require(s>r and 1000*(a*k*(s-r)+b*h*s)<c*b*k*(s-r),"panel budget")
        print("DISK|area=%d|upper_milli=%d"%(n,c))

def census(m):
    counts=Counter()
    for x in product(range(6),repeat=4):
        for size in (2,3,4):
            for dims in combinations(axes,size):
                live=True
                for i,j in combinations(dims,2):
                    extra=tuple(k for k in dims if k!=i and k!=j)
                    for ds in product((0,1),repeat=len(extra)):
                        y=x
                        for k,t in zip(extra,ds): y=shift(y,k,t)
                        if not strong((y,i,j)):live=False
                counts[size]+=int(live)
    require([counts[i] for i in (2,3,4)]==([4096,192,32] if m==1 else [4256,384,64]),"cube count")
    for x in product(range(6),repeat=4):
        for i,j in planes:
            p=(x,i,j)
            require(not base(p) or strong(p),"monotone extension")
            for k in axes:
                y=shift(x,k,-2*x[k]-int(k in (i,j)))
                require(strong(p)==strong((y,i,j)),"independent reflection")
    print("BLOCK|case=%d|sites=1296|large=%d|cubes=%d|four_cubes=%d"%(m,counts[2],counts[3],counts[4]))

def compile_terms(m,d):
    tiles,rest=build()
    deg=Counter(kind(k) for _,L,_ in rest for k in L)
    total=T*d*d
    factors=[]
    for t in tiles:
        require(4<=len(t)<=6,"panel pins")
        factors.append((t,set(),total//1000*(9,18,35)[len(t)-4]))
    # Untilting and using ones on primary variables and zeros on latent
    # variables gives a Rayleigh obstruction for the same support estimate
    # with the first-order suppression removed.
    direct=sum(c*len(P)*(len(P)-1) for P,L,c in factors)
    direct+=sum(T*d*len(P)*(len(P)-1) for P,L,n in rest)
    mult=Counter()
    for P,L,n in rest:
        cap=sum(deg[kind(a)] for a in L)
        mult[n]+=1
        require(n>=2,"single occurrences")
        damp=up(T*power(317,n),power(625,n))
        factors.append((P,L,min(T*d,d*damp+cap*T)))
    require(len(rest)==(3680 if m==1 else 3520),"face count")
    keys=sorted({kind(k) for P,L,_ in factors for k in P|L})
    require(len(deg)==(2848 if m==1 else 2624) and max(deg.values())==23,"latent degrees")
    require(len(keys)==(3010 if m==1 else 2788),"reference types")
    print("TYPES|case=%d|primary=%d|latent=%d|panels=%d|remaining=%d|singles=%s"%
          (m,len(keys)-len(deg),len(deg),len(tiles),len(rest),",".join("%d:%d"%p for p in sorted(mult.items()))))
    div=total*(len(keys)-len(deg))
    require(direct>div,"unattenuated comparator")
    print("CONTROL|case=%d|unattenuated_numerator=%d|denominator=%d"%(m,direct,div))
    ids={k:i for i,k in enumerate(keys)}
    terms=[{} for k in keys]
    for P,L,price in factors:
        points=[(ids[kind(k)],k[0],k in L) for k in P|L]
        for i,x,u in points:
            row=terms[i]
            for j,y,v in points:
                if i==j and x==y:continue
                diff=tuple(a-b for a,b in zip(y,x))
                require(all(-1<=a<=1 for a in diff),"factor span")
                key=(j,diff)
                value=T*d if u or v else price
                row[key]=row.get(key,0)+value
    for i,row in enumerate(terms):
        for (j,a),c in row.items():
            require(terms[j][i,tuple(-k for k in a)]==c,"symmetry")
    return keys,terms,total

def solve(m,d,keys,terms,total,axis,p,q,show):
    rows=[[(j,c*(p*p if v[axis]>0 else q*q if v[axis]<0 else p*q))
           for (j,v),c in t.items()] for t in terms]
    w=[U]*len(rows)
    for _ in range(32):
        y=[sum(c*w[j] for j,c in t) for t in rows]
        h=max(y)
        w=[a*U//h for a in y]
    require(min(w)>0,"strictly positive weights")
    y=[sum(c*w[j] for j,c in t) for t in rows]
    lo=min(a*U//(p*q*total*b) for a,b in zip(y,w))
    hi=max(up(a*U,p*q*total*b) for a,b in zip(y,w))
    require(hi*100<(97 if m==1 else 99)*U,"tilted comparison")
    print("ROW|case=%d|d=%d|axis=%d|p=%d|q=%d|min_floor_1e12=%d|max_ceil_1e12=%d"%
          (m,d,axis,p,q,lo,hi),flush=True)
    if show:
        for (X,*t),v in zip(keys,w):
            print("W|%d|%d|%d|%d|%s|%d"%(m,axis,p,q,",".join(map(str,(*X,*t))),v))

def main():
    global MODE
    require(sys.argv[1:] in ([],["--weights"]),"arguments")
    disk()
    for m,d in ((1,1600),(2,3500)):
        MODE=m
        census(m)
        keys,terms,total=compile_terms(m,d)
        for ax,p,q in [(3,1,1)]+[(i,p,q) for i in axes for p,q in ((3,2),(2,3))]:
            solve(m,d,keys,terms,total,ax,p,q,len(sys.argv)>1)
    print("PASS|cases=2|vectors=18|volume_uniform_conditional_on_analysis=YES|homogeneous_target=OPEN")

if __name__=="__main__":main()
