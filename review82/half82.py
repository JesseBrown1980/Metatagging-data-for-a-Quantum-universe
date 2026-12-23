#!/usr/bin/env python3
"""4D SU(2), weight exp(beta sum 1/2 Tr U_p). Part 1: upper bound of the box number e(2) = 2 log Z(2;4,4,4) - log Z(4;4,4,4) for every beta in
(0, 1/2], from estimates on the 2x2x2x2 torus only. Part 2: from this one number to a transfer-matrix gap on every cubic slice of even side >= 4. Names follow the note (project review 82). Integers only: every quantity is an integer in units of 1/S and is an
upper bound (up) unless its name starts with lo_. beta runs through cells [p/N, q/N]; numerators use the right end, denominators the left end."""
S = 10**36
K = 48                                                                       # series terms; tails are added explicitly


def need(ok, label):
    if not ok:
        raise ArithmeticError(label)


def ceil(a, b):
    return -(-a//b)


def mul(*v):
    r = S
    for x in v:
        r = ceil(r*x, S)
    return r


def pw(x, n):
    r = S
    for _ in range(n):
        r = ceil(r*x, S)
    return r


def lo_pw(x, n):
    r = S
    for _ in range(n):
        r = r*x//S
    return r


def over(x, lo_y):
    return ceil(x*S, lo_y)


FACT = [1]
for _k in range(1, 3*K):
    FACT.append(FACT[-1]*_k)


def series(p, q, shift, upper):
    """sum_k (p/2q)^(2k) / (k! (k+shift)!), rounded up (with tail) or down"""
    num, den, tot = p*p, 4*q*q, 0
    for k in range(K):
        t = num**k*S; d = den**k*FACT[k]*FACT[k + shift]
        tot += ceil(t, d) if upper else t//d
    if upper:
        need(2*num <= den*K*K, "series tail")                                # further terms halve at least
        tot += 2*ceil(num**K*S, den**K*FACT[K]*FACT[K + shift])
    return tot


class Coupling:
    """bounds valid for all couplings in [p/n, q/n]"""
    def __init__(self, p, q, n):
        self.z = series(q, n, 1, True); self.lo_z = max(S, series(p, n, 1, False))
        # a_m = I_{m+1}/I_1 = (beta/2)^m sum/(sum with shift 1)
        self.a = [S]+[over(ceil(q**m*series(q, n, m + 1, True), (2*n)**m), self.lo_z) for m in range(1, 10)]
        self.u = self.a[1]
        # a_m <= u^m for every m >= 2: a_m/beta^m <= 1/(2^m (m+1)!) and u/beta >= low
        low = series(p, n, 2, False)*S//(2*self.z)
        need(6*4*low*low >= S*S, "a_2 <= u^2"); need(192*low**3 >= S**3 and 10*low >= S, "a_m <= u^m, m >= 3")
        t = pw(self.u, 36); need(2*self.u <= S, "u <= 1/2")
        self.s4 = sum(pw(x, 4) for x in self.a[:9])+2*t                      # sum a_m^4
        self.even = sum(pw(x, 4) for x in self.a[0:9:2])+2*t; self.odd = sum(pw(x, 4) for x in self.a[1:9:2])+2*t
        b = [2*self.a[1]]+[ceil(m*self.a[m - 1]+(m + 2)*self.a[m + 1], m + 1) for m in range(1, 9)]
        self.plaq = sum(mul(pw(self.a[m], 3), b[m]) for m in range(9))+4*pw(self.u, 35)
        self.pair = 2*sum(mul(self.a[m], self.a[m], self.a[m + 1], self.a[m + 1]) for m in range(9))+4*t


def walk(q, n, d):
    """E z(2 beta |g_1+...+g_d|)^d for independent uniform g_i in SU(2), beta <= q/n"""
    # z^d = sum_k c_k (beta |G|)^(2k) / (k!(k+1)!) and E|G|^(2k) = c_k, with the same integers c_k (products of Narayana numbers)
    cur = [1]*K
    for _ in range(d - 1):
        new = []
        for k in range(K):
            t = 0
            for i in range(k + 1):
                w, r = divmod(FACT[k]*FACT[k + 1], FACT[i]*FACT[i + 1]*FACT[k - i]*FACT[k - i + 1]); need(r == 0, "Narayana"); t += cur[i]*w
            new.append(t)
        cur = new
    tot = 0
    for k in range(K):
        tot += ceil(q**(2*k)*cur[k]*cur[k]*S, n**(2*k)*FACT[k]*FACT[k + 1])
    num, den = q*q*d**4, n*n; need(2*num <= den*K*K, "walk tail")
    return tot+2*ceil(num**K*S, den**K*FACT[K]*FACT[K + 1])


def cube_root_up(x):
    """least y with (y/S)^3 >= x/S"""
    t = x*S*S; lo, hi = 0, 1 << (t.bit_length()//3+1)
    while hi-lo > 1:
        c = (lo+hi)//2
        if c**3 >= t:
            hi = c
        else:
            lo = c
    return hi


def slice_data(c1, c2, q, n):
    """bounds on the 2^3 torus at coupling c1 (c2 = doubled coupling, q/n = right end of c1): W0, w1, w2, E F2^2, B2"""
    u = c1.u; ef2 = mul(pw(over(c2.z, lo_pw(c1.lo_z, 2)), 4), c2.s4)
    b2 = over(walk(q, n, 2), lo_pw(c1.lo_z, 8))
    vac = mul(c1.even, c1.even)+mul(c1.odd, c1.odd)
    w0 = vac+mul(2*pw(u, 4), ef2-S)+mul(pw(u, 4), ef2, b2-S)
    return w0, mul(pw(u, 2), ef2, b2-S), mul(pw(u, 4), ef2, b2-S), ef2, b2


def base(p, q, n):
    """x, y1, y2, y3: U[0] <= 1+x and |U[f]| <= y_j on the 2^4 torus"""
    c1, c2, c4 = Coupling(p, q, n), Coupling(2*p, 2*q, n), Coupling(4*p, 4*q, n); u = c1.u
    w0, w1, w2, ef2, b2 = slice_data(c1, c2, q, n); t0, t1, t2, _, _ = slice_data(c2, c4, 2*q, n)
    avv = mul(w0, w0)+3*mul(w1, w1)+4*mul(w2, w2); vmax = w0+3*w1+4*w2
    m = mul(pw(over(c2.z, lo_pw(c1.lo_z, 2)), 24), t0+3*t1+4*t2)              # E F^2
    r = walk(q, n, 3); B = over(mul(r, cube_root_up(r)), lo_pw(c1.lo_z, 24)) # exponent 4/3
    ins = lambda v, g: mul(c1.s4, v)+g*mul(2*pw(u, 4)+mul(pw(u, 2), b2-S), ef2)
    p1, q2, qa = ins(c1.plaq, 2), ins(c1.s4-S, 3), ins(c1.pair, 4); qd = 4*mul(pw(u, 2), ef2, S+b2)
    q4 = 24*mul(p1, p1)+12*mul(qa, qa)+6*mul(qd, qd)+12*mul(q2, q2)
    x = avv-S+2*mul(pw(u, 4), q4)+2*mul(pw(u, 6), m)+mul(m, 492*pw(u, 8)+mul(2*pw(u, 6), B-S))
    m2 = 4*mul(vmax+q2, vmax+q2)+8*mul(qa, qa)+4*mul(qd, qd)
    y2 = mul(pw(u, 4), m, B-S); y1 = mul(pw(u, 4), m2)+32*mul(pw(u, 6), m)+y2; y3 = mul(pw(u, 6), m, B-S)
    return x, y1, y2, y3


PLANES = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]


def bits(*pl):
    return sum(1 << PLANES.index(t) for t in pl)


def span(*pl):
    o = [0]
    for t in pl:
        o += [v | bits(t) for v in o]
    return o


def through(f, k):
    return f & bits(*[t for t in PLANES if k in t])


def star(f):
    return any(through(f, k) == f for k in range(4))


def double(U, d):
    em = through(63, d); bs = [f for f in range(64) if f & em == 0]; N = {}
    for e in [f for f in range(64) if f & ~em == 0]:
        N[e] = sum(mul(U[e | b], U[e | b]) for b in bs)
        for b in bs[1:]:
            N[e | b] = N[e] if e else sum(mul(U[c]+U[c ^ b], U[c]+U[c ^ b]) for c in bs if c < c ^ b)-S
    for f in range(64):
        if not star(f):
            N[f] = min(N[through(f, k)] for k in range(4) if through(f, k))
    return N


def total(x, y1, y2, y3):
    """bound of Z(2;4,4,4)"""
    y = {1: y1, 2: y2, 3: y3}
    U = {f: y[max(bin(through(f, k)).count("1") for k in range(4))] if f else S+x for f in range(64)}
    N1 = double(U, 1); N2 = double(N1, 2); g = bits((0, 1))
    s0 = sum(mul(N1[e | c]+N1[e | c | g], N1[e | c]+N1[e | c | g]) for e in span((0, 2), (1, 2)) for c in span((0, 3), (1, 3)))
    tot = mul(s0, s0)
    for e in span((0, 3), (1, 3), (2, 3))[1:]:
        t = sum(N2[e | b] for b in span((0, 1), (0, 2), (1, 2))); tot += mul(t, t)
    return tot


def cell(p, q, n):
    b = base(p, q, n); t = total(*b)
    return b, mul(t, t)                                                      # exp of the bound of e(2)


CELLS = [(0, 200), (200, 260), (260, 300), (300, 330), (330, 350), (350, 366)]+[(k, k + 2) for k in range(366, 400, 2)]
E2 = 359                                                                     # certified: e(2) <= E2/10000


def exp_down(a, b):
    """lower bound of exp(a/b)"""
    return S+S*a//b+S*a*a//(2*b*b)+S*a**3//(6*b**3)


def box():
    need(CELLS[0][0] == 0 and CELLS[-1][1] == 400 and all(a[1] == b[0] for a, b in zip(CELLS, CELLS[1:])), "cover")
    for p, q in CELLS:
        b, v = cell(p, q, 800); need(v <= exp_down(E2, 10000), "cell")
        print("CELL|beta=[%d/800,%d/800]|x_1e9=%d|y1_1e9=%d|y2_1e9=%d|y3_1e9=%d|exp(e2)-1_1e9<=%d|PASS"
              % ((p, q)+tuple(ceil(t*10**9, S) for t in b)+(ceil((v-S)*10**9, S),)))
    print("BOX|beta in (0,1/2]|e(2)<=%d/10000" % E2)


# ---- part 2: radii r are integers in units of 1/S, G(r) = (1+r)^2/(1+r^2)

def root_down(x, n):
    lo, hi = 0, 1 << (x.bit_length()//n+1)
    while hi-lo > 1:
        c = (lo+hi)//2
        if c**n <= x:
            lo = c
        else:
            hi = c
    return lo


def seed():
    """least r with G(r) >= exp(E2/10000); exp(x) <= 1+x+x^2/2+x^3/5 for 0 <= x <= 1/4"""
    a, b = E2, 10000; need(4*a <= b, "seed range"); top = 10*b**3+10*a*b*b+5*a*a*b+2*a**3
    lo, hi = 0, S//4
    while hi-lo > 1:
        c = (lo+hi)//2
        if (S+c)**2*10*b**3 >= top*(S*S+c*c):
            hi = c
        else:
            lo = c
    return hi


def side(r, n):
    """least s <= 1/4 with (1+r)^(2q)/(1+r^(2q)) <= G(s), q = (n+1)/n; n-th powers"""
    m = n+1; low = root_down(r**(2*m)*S**n//S**(2*m), n)                     # floor of S (r/S)^(2q)

    def holds(s):
        return (S+r)**(2*m)*(S*S+s*s)**n*S**n <= (S+s)**(2*n)*(S+low)**n*S**(2*m)
    lo, hi = r-1, S//4; need(holds(hi), "side radius above 1/4")
    while hi-lo > 1:
        c = (lo+hi)//2
        if holds(c):
            hi = c
        else:
            lo = c
    return hi


def gap():
    r, n, N, D = seed(), 2, 835, 1000                                        # claim: second eigenvalue <= (835/1000) first eigenvalue
    first = r
    while True:
        need(r*D**n <= S*N**n, "rate at n = %d" % n)
        if 121*r*D**n <= S*N**n:
            break
        s = r
        for _ in range(3):
            s = side(s, n)
        r = root_down(s**(n+1)*S**n//S**(n+1), n)+1; n += 1
    # doublings: transverse factor 11/5 for r <= 1/24, q <= 2: 25(1+r)^4(1+s^2) <= 25(1+s)^2, s = 11r/5, as a polynomial with signs 0 + - - - - -
    p, c = [25, 110, 121, 0, 0, 0, 0], [0]*7
    for i, v in enumerate((1, 4, 6, 4, 1)):
        c[i] += 25*v; c[i+2] += 121*v
    d = [v-w for v, w in zip(p, c)]
    need(d[0] == 0 and d[1] > 0 and all(v < 0 for v in d[2:]) and sum(v*24**(5-i) for i, v in enumerate(d[1:])) > 0, "factor 11/5")
    need(121*r <= S and 11**3 < 11*125, "round")
    print("GAP|seed_radius_1e9=%d|single_steps_to_n=%d|radius_there_1e15=%d|lambda1/lambda0<=835/1000 on every cubic slice of side 2n, n>=2"
          % (ceil(first*10**9, S), n, ceil(r*10**15, S)))


def main():
    box()
    gap()
    print("RESULT|SU(2), d=4, 0<beta<=1/2|PASS")


if __name__ == "__main__":
    main()
