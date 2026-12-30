"""All lives: every H is a fork.  Each life is followed alone from birth to the end with its own arrow (eighths of a turn); at the end the arrows
of the lives that arrive in the same world are added.  No state is ever carried."""
from ring import value


def lives(n, gates):
    """{end world: number of lives with arrow 0..7}, number of forks"""
    end, forks = {}, sum(g[0] == 'H' for g in gates)
    stack = [(0, 0, 0)]                                      # next gate, world, arrow
    while stack:
        i, w, e = stack.pop()
        while i < len(gates):
            g, *q = gates[i]
            i += 1
            one = w >> q[0] & 1
            if g == 'H':                                     # to 0 with the same arrow, to 1 with half a turn if it was 1
                stack.append((i, w | 1 << q[0], (e+4*one) % 8))
                w &= ~(1 << q[0])
            elif g == 'X':
                w ^= 1 << q[0]
            elif g == 'CX':
                w ^= one << q[1]
            elif g == 'CZ':
                e += 4*(one & w >> q[1])
            else:
                e += one*{'T': 1, 'S': 2, 'Z': 4, 'Sd': 6, 'Td': 7}[g]
        end.setdefault(w, [0]*8)[e % 8] += 1
    return end, forks


def expect(n, gates, mask):
    end, forks = lives(n, gates)
    a = b = 0
    for w, c in end.items():
        p, q, r, s = (c[i]-c[i+4] for i in range(4))
        sign = 1-2*(bin(w & mask).count('1') & 1)
        a += sign*(p*p+q*q+r*r+s*s)
        b += sign*(p*q+q*r+r*s-s*p)
    return value(a, b, forks)
