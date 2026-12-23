"""Integer bounds for an aligned exterior of a 6 by 3 pair. The core interval primitives are from transfer75.py."""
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


def add(x,y):return (x[0]+y[0],x[1]+y[1])
def sub(x,y):return (x[0]-y[1],x[1]-y[0])
def radius(x,v):return x[0]-v,x[1]+v
def factorial(n):
    v=1
    for i in range(1,n+1):v*=i
    return v
def atan_inv(d):
    # Enclose an alternating series with 40 terms.
    w=(0,0)
    for j in range(40):
        a=rat(1,(2*j+1)*power(d,2*j+1))
        w=add(w,a) if j%2==0 else sub(w,a)
    return w[0],w[1]+rat(1,81*power(d,81))[1]
def pi():
    return sub(mul(rat(16),atan_inv(5)),mul(rat(4),atan_inv(239)))

def table(n,d,R):
    return [rat(1)]+[kappa(n,d,j) for j in range(1,R+1)]
def compute(m,n,d,R,case):
    K=table(5,2,R)
    H=table(10,1,R)
    B=table(4*n,d,R)
    # The path has two length-10 fields and m fields with length 4*gamma.
    def path(i):
        if case=="off":return rat(int(i==0))
        if case=="plane23":return interval_power(H[i],m+2)
        return mul(interval_power(H[i],2),interval_power(B[i],m))
    a=[interval_power(v,m) for v in K]
    b=[mul(rat(j+1),interval_power(v,18-m)) for j,v in enumerate(K)]
    h=[mul(rat(j+1),path(j)) for j in range(R+1)]
    eps=ceil_div(2*power(5,2*R+2)*D,power(factorial(R+1),2))
    require((R+2)*(R+2)>50,"profile tail")
    for v in (b,h,[mul(rat(i+1),u) for i,u in enumerate(a)]):
        require(sum((i+1)*u[1] for i,u in enumerate(v))+eps<128*D,"profile norm")
    z=[(0,0)]*(R+1)
    for i,u in enumerate(b):
        for j,v in enumerate(h):
            w=mul(u,v)
            for k in range(abs(i-j),min(R,i+j)+1,2):
                z[k]=add(z[k],w)
    e=o=sgn=(0,0)
    for i in range(R+1):
        c=mul(z[i],a[i])
        val=mul(rat(i+1),c)
        if i%2==0:e=add(e,val)
        else:
            o=add(o,val)
            t=mul(c,rat(i+1,i*(i+2)))
            sgn=add(sgn,t) if i%4==1 else sub(sgn,t)
    delta=3*128*128*eps
    e=radius(e,delta)
    o=radius(o,delta)
    tvnum=radius(mul(mul(rat(4),inv(pi())),sgn),delta)
    mass=radius(z[0],delta)
    require(o[0]>0 and e[0]>o[1] and tvnum[0]>0,"interval signs")
    return mul(o,inv(e)),mul(tvnum,inv(mass))

def paths():
    # Neighboring transverse planes at offsets +/-1 have the same prices.
    for i,j in ((0,1),(2,3)):
        for m in (2,4):
            a=(6-m)//2
            edges=[(a,0,j),(6-a,0,j)]+[(x,1,i) for x in range(a,6-a)]
            high=0
            for x,y,u in edges:
                flags=[]
                for k in range(4):
                    if k in (i,j):continue
                    for delta in (0,-1):
                        pos=[0]*4
                        pos[i]=x
                        pos[j]=y
                        pos[k]=delta
                        h=next((t for t in range(4) if t not in (u,k) and pos[t]%3),4)
                        flags.append(h==4 or any(t<h and pos[t]%3!=1 for t in (u,k)))
                require(len(set(flags))==1,"mixed path staples")
                high+=int(flags[0])
            require(high==(2 if i==0 else m+2),"path geometry")

def main():
    paths()
    grid=((1,5000),(1,4000),(1,100),(1,10),(1,4),(1,2),(7,10),(1,1),(3,2),(2,1),(5,2))
    F=power(10,12)
    def bounds(x):
        a,b=x
        L,R=a*F//D,ceil_div(b*F,D)
        require(R-L==1,"display width")
        return str(L)+","+str(R)
    def check(m,n,d,case):
        tup=compute(m,n,d,32,case)
        for a,b in zip(tup,compute(m,n,d,40,case)):
            require(max(a[0],b[0])<=min(a[1],b[1]),"cutoff consistency")
        print("WALL|m=%d|case=%s|gamma=%d/%d|contrast_1e12=%s|sign_test_1e12=%s"%
              (m,case,n,d,bounds(tup[0]),bounds(tup[1])))
        return tup
    for w in (4,2):
        check(w,5,2,"off")
        for n,d in grid:
            last=check(w,n,d,"plane01")
        require(last==check(w,1,5000,"plane23"),"full field match")
        require(10000*last[0][0]>(1027 if w==4 else 5187)*D,"endpoint")
    print("PASS|interior=27|sign_choices=4|cutoffs=32,40|uniform_exterior_upper=NO")
if __name__=="__main__": main()
