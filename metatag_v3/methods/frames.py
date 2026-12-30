"""Frame by frame: the whole state is carried from one frame to the next."""
from ring import ZERO, ONE, add, sub, turn, size2, value


def play(n, gates):
    """amplitudes in units of 1/root2^(number of H)"""
    s, h = [ZERO]*(1 << n), 0
    s[0] = ONE
    for g, *q in gates:
        a = 1 << q[0]
        if g == 'H':
            h += 1
            for i in range(1 << n):
                if not i & a:
                    s[i], s[i | a] = add(s[i], s[i | a]), sub(s[i], s[i | a])
        elif g == 'X':
            for i in range(1 << n):
                if not i & a:
                    s[i], s[i | a] = s[i | a], s[i]
        elif g in ('T', 'S', 'Z', 'Sd', 'Td'):
            e = {'T': 1, 'S': 2, 'Z': 4, 'Sd': 6, 'Td': 7}[g]
            s = [turn(x, e) if i & a else x for i, x in enumerate(s)]
        else:
            b = 1 << q[1]
            if g == 'CX':
                s = [s[i ^ b] if i & a else s[i] for i in range(1 << n)]
            elif g == 'CZ':
                s = [turn(x, 4) if i & a and i & b else x for i, x in enumerate(s)]
            else:
                raise ValueError(g)
    return s, h


def expect(n, gates, mask):
    """mean of the product of the signs of the particles in mask, as (a, b, k) = (a + b root 2)/2^k"""
    s, h = play(n, gates)
    a = b = 0
    for i, x in enumerate(s):
        u, v = size2(x)
        sign = -1 if bin(i & mask).count('1') % 2 else 1
        a, b = a+sign*u, b+sign*v
    return value(a, b, h)
