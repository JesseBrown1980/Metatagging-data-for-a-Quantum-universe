"""Whole numbers a + b w + c w^2 + d w^3 with w^4 = -1 (w is one eighth of a turn, w^2 = i, w - w^3 = root 2)."""
ZERO, ONE, ROOT2 = (0, 0, 0, 0), (1, 0, 0, 0), (0, 1, 0, -1)


def add(x, y):
    return x[0]+y[0], x[1]+y[1], x[2]+y[2], x[3]+y[3]


def sub(x, y):
    return x[0]-y[0], x[1]-y[1], x[2]-y[2], x[3]-y[3]


def turn(x, e):
    """x w^e"""
    for _ in range(e % 8):
        x = -x[3], x[0], x[1], x[2]
    return x


def mul(x, y):
    r = ZERO
    for i, k in enumerate(y):
        t = turn(x, i)
        r = r[0]+k*t[0], r[1]+k*t[1], r[2]+k*t[2], r[3]+k*t[3]
    return r


def size2(x):
    """|x|^2 = A + B root 2"""
    a, b, c, d = x
    return a*a+b*b+c*c+d*d, a*b+b*c+c*d-d*a


def value(a, b, k):
    """(a + b root 2)/2^k in lowest form"""
    while k and a % 2 == 0 and b % 2 == 0:
        a, b, k = a//2, b//2, k-1
    return a, b, k
