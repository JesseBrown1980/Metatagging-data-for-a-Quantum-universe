"""Finite SU(2) comparison for a 2^3 slice and the 4D central-flux obstruction.

No project dependencies. All interval endpoints are nonnegative integers
divided by D. Inequalities rely on the accompanying analytic note.
"""
from itertools import combinations, product, permutations
from math import isqrt

def require(ok, why):
    if not ok:
        raise ValueError(why)


def power(x,n):
    require(n>=0, "power")
    v=1
    for _ in range(n):
        v*=x
    return v


def ceil_div(a,b):
    require(b>0, "denominator")
    return -((-a)//b)


D=power(10,60)


def mul(x,y):
    return (x[0]*y[0]//D,ceil_div(x[1]*y[1],D))


def rat(n,d=1):
    require(n>=0, "nonnegative")
    return (n*D//d, ceil_div(n*D,d))


def inv(x):
    require(x[0]>0,"inverse")
    return (D*D//x[1],ceil_div(D*D,x[0]))


def interval_power(x,n):
    p=(D,D)
    for _ in range(n):
        p=mul(p,x)
    return p


def series(n,d,m,steps=56):
    # Z_m(b^2) for b=n/d, cosh(sqrt(6)b) if m=0, exp(b) if m=-1.
    def quotient(j):
        if m==0:
            return 6*n*n,d*d*2*j*(2*j-1)
        if m==-1:
            return n,j*d
        return n*n,4*d*d*j*(j+m-1)
    a=b=D
    lo=hi=D
    for k in range(1,steps+1):
        x,y=quotient(k)
        a,b=a*x//y,ceil_div(b*x,y)
        lo+=a
        hi+=b
    x,y=quotient(steps+1)
    require(x<y,"Taylor tail")
    return (lo,hi+ceil_div(b*x,y-x))


def kappa(n,d,r):
    p=rat(1)
    for j in range(1,r+1):
        p=mul(p,rat(n,2*d*(j+1)))
    return mul(p,mul(series(n,d,r+2),inv(series(n,d,2))))


def faces(dim):
    return [((x,i),(x,j),(x^(1<<i),j),(x^(1<<j),i))
            for x in range(1<<dim) for i,j in combinations(range(dim),2)]


def spatial():
    faces3=faces(3)
    ids=(14,2,8,3,9,22,10,4,15,16,11,0,1,18)
    seen=set()
    chosen=[]
    for k in ids:
        fresh=set(faces3[k])-seen
        require(fresh, "fresh integration link")
        chosen.append(min(fresh))
        seen.update(faces3[k])
    require(len(seen)==24 and len(set(chosen))==14,"independent family")
    # Verify a uniform fractional covering via translations and permutations.
    idx={frozenset(f):i for i,f in enumerate(faces3)}
    count=[0]*24
    for p in permutations(range(3)):
        for offset in range(8):
            for k in ids:
                row=frozenset((offset ^ sum(((x>>i)&1)<<p[i] for i in range(3)),p[j])
                              for x,j in faces3[k])
                count[idx[row]]+=1
    require(count==[28]*24,"cover")
    loops=[{(x,i),(x^(1<<i),i)} for x in range(8) for i in range(3) if (x>>i)&1==0]
    require(len(loops)==12 and len(set.union(*loops))==24,"winds")
    for f in faces3:
        require(all(len(set(f))==4 and set(f)-w for w in loops),"loop vs face")
        for g in faces3:
            if f!=g:
                require(all((set(f)^set(g))-w for w in loops),"mixed second moment")
    print("SLICE|edges=24|faces=24|fresh=14|images=48|copies_per_face=28|windings=12")


def curvature(L):
    def shift(x,k,s):
        return x[:k]+((x[k]+s)%L,)+x[k+1:]
    def sign(x,k):
        return 1-2*(sum(x[:k])%2)
    def a(x,k):
        return (1,-1,0,0)[k]*(1-2*(sum(x)%2))
    E=Q=total=0
    for x in product(range(L),repeat=4):
        require(sum(a(x,i)-a(shift(x,i,-1),i) for i in range(4))==0,"horizontal")
        E+=sum(a(x,i)*a(x,i) for i in range(4))
        for i,j in combinations(range(4),2):
            y,z=shift(x,i,1),shift(x,j,1)
            require(sign(x,i)*sign(y,j)*sign(z,i)*sign(x,j)==-1,"flux")
            curl=a(x,i)+a(y,j)-a(z,i)-a(x,j)
            Q+=curl*curl
            total+=1
    require(Q==16*E and E>0,"curvature")
    print("FLUX|L=%d|negative_faces=%d|norm=%d|curl_norm=%d|BE=2-16beta"%(L,total,E,Q))


def ratio(n,d):
    low,high=kappa(n,d,1)
    require(0<low<=high and 4*d*high<n*D,"Bessel upper")
    vacuum=series(n,d,0)[0]
    upper_mean=interval_power(series(12*n,7*d,2),14)[1]
    upper_l2=interval_power(series(24*n,7*d,2),7)[1]
    R=ceil_div(upper_l2*D,vacuum)
    degree_two=ceil_div((isqrt(11*D*D)+1)*high*high,2*D*D)
    require(3*n<4*d,"Poisson domain")
    rest=ceil_div(power(3*n,4)*D,power(4*d,4))
    all_upper=ceil_div((degree_two+rest)*R,D)
    # In the untwisted sector there is no degree-two mode.
    lower=low*low*vacuum*D//(upper_mean*(D*D+R*rest))
    # Variant using the supremum of the spatial weight only for degree >= 4.
    simple=ceil_div(degree_two*R,D)+ceil_div(series(24*n,d,-1,120)[1]*power(n,4)*D,
                                             power(4*d,4)*vacuum)
    require(0<lower<all_upper,"ordered")
    scale=power(10,12)
    print("RATIO|beta=%d/%d|lower_floor_1e12=%d|upper_ceil_1e12=%d|elementary_upper_ceil_1e12=%d|strict=%d"%
          (n,d,lower*scale//D,ceil_div(all_upper*scale,D),ceil_div(simple*scale,D),int(all_upper<D)))
    return lower,all_upper,simple


def main():
    spatial()
    for L in (2,4,6,8):
        curvature(L)
    for n,d in ((1,10),(1,5),(13,40),(1,3),(17,50),(2,5),(1,2),(11,20),(3,5)):
        low,hi,plain=ratio(n,d)
        if (n,d)==(17,50):
            require(10*hi<D and plain<D,"small torus test")
    print("SCOPE|finite_slice=YES|volume_independent_mass_claim=NO|continuum=OPEN")


if __name__=="__main__":
    main()
