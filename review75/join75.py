"""SU(2) Wilson flux across two cubes with a shared wall, beta=5/2.
Fixed-point bounds for characters. Standalone run imports transfer75.py.
"""
from math import factorial
from transfer75 import D,rat,ceil_div,mul,inv,kappa,interval_power,power,require


def add(x,y):
    return x[0]+y[0],x[1]+y[1]


def total_char(c,f,g):
    # Integral of three class functions. The spin labels are doubled.
    a=b=0
    for i,x in enumerate(f):
        for j,y in enumerate(g):
            v=mul(x,y)
            for k in range(abs(i-j),min(len(c)-1,i+j)+1,2):
                p,q=mul(v,c[k])
                a+=p
                b+=q
    return a,b


def joined(R):
    # All infinite profiles have norm sum(d_r * |c_r|) < 8.
    # A truncation removes at most eps from each of w and u.
    require(R>=20,"tail regime")
    eps=ceil_div(2*(R+2)*D*power(5,R+1),power(4,R+1)*factorial(R+1))
    w=[]
    kr=[]
    for r in range(R+1):
        t=kappa(5,2,r) if r else rat(1)
        w.append(mul(rat(r+1),t))
        kr.append(t)
    require(sum((i+1)*x[1] for i,x in enumerate(w))+eps<8*D,"profile norm")
    z=[]
    h=[]
    for r,t in enumerate(kr):
        kernel=interval_power(t,4)
        z.append(mul(w[r],kernel))
        pair=add(w[r-1] if r else (0,0), w[r+1] if r<R else (0,0))
        h.append(mul(mul(pair,rat(1,2)),kernel))

    def moment(f,g):
        a,b=total_char(w,f,g)
        return max(0,a-20480*eps),b+20480*eps

    mass=moment(z,z)
    mean=mul(moment(h,z),inv(mass))
    mixed=mul(moment(h,h),inv(mass))
    m2=mul(mean,mean)
    corr=mixed[0]-m2[1],mixed[1]-m2[0]
    require(0<corr[0]<=corr[1],"nonzero connected covariance")
    return mean,corr,kr[1]


def main():
    a,b,k=joined(32)
    for v,w in zip((a,b,k),joined(24)):
        require(max(v[0],w[0])<=min(v[1],w[1]),"two cutoff check")
    L=power(10,18)
    for n in (1,2,3):
        damp=interval_power(k,n*n-1)
        single=mul(damp,a)
        cov=mul(interval_power(damp,2),b)
        require(cov[0]>0 and cov[0]*L>D,"visible covariance")
        print("JOIN|side=%d|mean_floor_1e18=%d|mean_ceil_1e18=%d|cov_floor_1e18=%d|cov_ceil_1e18=%d"%
              (n,single[0]*L//D,ceil_div(single[1]*L,D),cov[0]*L//D,ceil_div(cov[1]*L,D)))
    print("PASS|cutoffs=24,32|shared_wall=YES|isolated_pair_only=YES")


if __name__=="__main__":
    main()
