"""Independent Review 72 page 6 check. Python 3, only integer arithmetic.

Set x/y = beta^2. The Taylor multiplier is max B^2(1+B) for
0 <= B <= 5. All printed decimal ceilings are rounded outwards.
"""
from math import gcd


def require(condition, reason):
    if not condition:
        raise ArithmeticError(reason)


def upper(a, b, scale):
    require(a >= 0 and b > 0, "sign")
    return (a*scale + b-1)//b


def budget(n, d, coefficient):
    x, y = n*n, d*d
    # d0 = (251/250)(79/200) t (40 + coefficient*t)/384
    p = 251*79*x*(40*y + coefficient*x)
    q = 250*200*384*y*y
    # The first contribution is [rho/4 - (23/100)/e_*]/16.
    r = 1024*y*y - 441*x*x
    u = 16*y*y - 25*x*x
    require(r > 0 and u > 0, "positive denominators")
    a = 256*y*y*(1600*y*y) - 23*u*r
    b = 16*r*1600*y*y
    # Add (251/500)d0 + d0^2 with a common denominator.
    top = a*500*q*q + b*p*(251*q+500*p)
    bot = b*500*q*q
    g = gcd(top, bot)
    return top//g, bot//g


def main():
    coefficient = 5*5*(1+5)
    require(coefficient == 150, "Taylor bound at B=5")
    for n,d in ((13,40),(1,3),(169,500),(17,50)):
        x,y = budget(n,d,125)
        a,b = budget(n,d,coefficient)
        require(x*b < a*y, "larger than draft")
        require(2500*a < 13*b, "variance cap")
        print("PAGE6|beta=%d/%d|coefficient=%d|budget=%d/%d|ceil_1e7=%d|ceil_1e12=%d|cap=13/2500"
              % (n,d,coefficient,a,b,upper(a,b,10000000),upper(a,b,1000000000000)))
    a,b = budget(17,50,300)
    require(2500*a >= 13*b, "inflated coefficient control")
    print("PASS|endpoints=4|inflated_300=REJECT|integer_arithmetic=YES")


if __name__ == "__main__":
    main()
