"""Backwards: the question itself is carried from the last frame to the birth.  No state and no life is used.
A question is a sum of terms c i^r X^x Z^z (x, z = masks); at birth only the terms without X count."""
from ring import ZERO, ONE, ROOT2, add, mul, turn, value


def expect(n, gates, mask):
    q, j = {(0, mask): ONE}, 0
    for g, *p in reversed(gates):
        a, new = 1 << p[0], {}

        def put(x, z, c):
            new[x, z] = add(new.get((x, z), ZERO), c)
        if g in ('T', 'Td'):
            j += 1
        for (x, z), c in q.items():
            one, sign = bool(x & a), bool(z & a)
            if g == 'H':
                put(x & ~a | (a if sign else 0), z & ~a | (a if one else 0), turn(c, 4) if one and sign else c)
            elif g == 'X':
                put(x, z, turn(c, 4) if sign else c)
            elif g == 'Z':
                put(x, z, turn(c, 4) if one else c)
            elif g in ('S', 'Sd'):
                put(x, z ^ a if one else z, turn(c, 6 if g == 'S' else 2) if one else c)
            elif g in ('T', 'Td'):
                if one:
                    put(x, z, c)
                    put(x, z ^ a, turn(c, 6 if g == 'T' else 2))
                else:
                    put(x, z, mul(c, ROOT2))
            else:
                b = 1 << p[1]
                if g == 'CX':
                    put(x ^ (b if one else 0), z ^ (a if z & b else 0), c)
                else:
                    put(x, z ^ (b if one else 0) ^ (a if x & b else 0), turn(c, 4) if one and x & b else c)
        q = {k: v for k, v in new.items() if v != ZERO}
    t = ZERO
    for (x, z), c in q.items():
        if not x:
            t = add(t, c)
    a, b = t[0], t[1]
    if t[2] or t[1] != -t[3]:
        raise ValueError('a mean value must be real')
    if j % 2:
        a, b, j = 2*b, a, j+1
    return value(a, b, j//2)
