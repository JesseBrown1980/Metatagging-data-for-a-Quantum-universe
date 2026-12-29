#!/usr/bin/env python3
"""The eleven predictions of PREDICTIONS.md, one after the other, in whole numbers.  Every mean is computed by three different methods that must agree.
usage: experiments.py [file for the lives of the demonstration world]"""
import random
import sys
from itertools import product
from pathlib import Path
from tags import World, frames, lives, show

DONE = []
HALF, NOTHING = (1, 0, 1), (0, 0, 0)


def tell(number, what, ok, saw):
    DONE.append(ok)
    print('%2s %-4s %-72s %s' % (number, 'OK' if ok else 'NO', what, saw), flush=True)


def chance_of_one(mean):
    """(1 - <Z>)/2"""
    a, b, k = mean
    return frames.value((1 << k)-a, -b, k+1)


def strangers():
    r, pairs, tied, most = random.Random(29), 0, 0, 0
    for _ in range(60):
        n = r.randint(3, 5)
        w = World([('particle', 'place %d' % i) for i in range(n)])
        for _ in range(r.randint(5, 14)):
            g = r.choice(('H', 'H', 'H', 'T', 'S', 'CX', 'CX', 'CZ'))
            w.do(g, *r.sample(range(n), 2 if g[0] == 'C' else 1))
        for i in range(n):
            for j in range(i):
                strong = any(x != NOTHING for x in w.tied(i, j))
                if j in w.met[i]:
                    tied += strong
                    most += 1
                else:
                    pairs += 1
                    if strong:
                        raise ValueError('strangers are tied')
    tell(1, 'strangers (never met, not even through others) are tied by exactly 0', pairs > 50 and tied > 20, '%d pairs of strangers, 9 directions each, all 0; of %d pairs that met, %d are tied' % (pairs, most, tied))


def bell():
    # directions of the second side: W = (Z + X)/root 2, V = (Z - X)/root 2
    best = max(abs(a0*b0+a0*b1+a1*b0-a1*b1) for a0, a1, b0, b1 in product((1, -1), repeat=4))
    tell(2, 'Bell test, tags fixed at birth: all 16 ways to fix them', best == 2, 'best score %d (mixing them cannot beat the best)' % best)
    turn_b = {'W': ('S', 'H', 'T', 'H'), 'V': ('S', 'H', 'Td', 'H')}
    total, side, sides = [0, 0, 0], set(), set()
    for a, b in product('ZX', 'WV'):
        w = World([('electron', 'left'), ('electron', 'right')]).do('H', 0).do('CX', 0, 1)
        for g in turn_b[b]:
            w.do(g, 1)
        x = w.ask({0: a, 1: 'Z'})
        sign = -1 if (a, b) == ('X', 'V') else 1
        k = 4-x[2]
        total = [total[0]+sign*x[0]*(1 << k), total[1]+sign*x[1]*(1 << k), 4]
        side.add((a, w.ask({0: a})))
        sides.add((b, w.ask({1: 'Z'})))
    s = frames.value(*total)
    square = frames.value(s[0]**2+2*s[1]**2, 2*s[0]*s[1], 2*s[2])
    tell(3, 'Bell test, exact engine', s == (0, 2, 0) and square == (8, 0, 0), 'S = %s, S^2 = %s' % (show(s), show(square)))
    tell(4, 'one side cannot see what the other side chose', len(side) == 2 and len(sides) == 2 and {v for _, v in side | sides} == {NOTHING}, 'its own chances are 1/2 in all four cases')


def ways():
    def world(inside, erase):
        w = World([('particle', 'two ways'), ('note', 'inside the world')]).do('H', 0)
        for _ in range(inside+erase):
            w.do('CX', 0, 1)
        return w.do('H', 0)
    w = world(0, 0)
    end, _ = lives.lives(2, w.gates)
    dark = chance_of_one(w.ask({0: 'Z'}))
    tell(5, 'two ways, no memory: chance at the dark place', dark == NOTHING, show(dark))
    arrive = [e for e, c in enumerate(end[1]) for _ in range(c)]
    tell(6, 'all lives written down outside the world', dark == NOTHING and arrive == [0, 4] and len(w.rows) > 9,
         'still 0; %d lives reach the dark place with arrows %s eighths: they cancel' % (len(arrive), ' and '.join(map(str, arrive))))
    x = chance_of_one(world(1, 0).ask({0: 'Z'}))
    tell(7, 'one note about the way written inside the world', x == HALF, show(x))
    x = chance_of_one(world(1, 1).ask({0: 'Z'}))
    tell(8, 'the note inside is erased before the ways meet', x == NOTHING, show(x))


def faint():
    saw = []
    for n in range(7):
        w = World([('particle', 'two ways')]+[('faint note', str(i)) for i in range(n)]).do('H', 0)
        for i in range(1, n+1):
            w.do('H', i)
            for g, *q in (('T', 0), ('T', i), ('CX', 0, i), ('Td', i), ('CX', 0, i)):      # a quarter turn of the note if the particle takes way 1
                w.do(g, *q)
        x, y = w.ask({0: 'X'}), w.ask({0: 'Y'})
        a = sum((u*u+2*v*v)*(1 << 40-2*m) for u, v, m in (x, y))
        b = sum(4*u*v*(1 << 40-2*m) for u, v, m in (x, y))//2
        saw.append(frames.value(a, b, 40))
    tell(9, 'n faint notes inside: squared visibility', saw == [frames.value(1, 0, n) for n in range(7)], ', '.join(map(show, saw)))


def twins():
    saw = {}
    for kind, names in product(('boson', 'fermion'), (0, 1)):
        w = World([(kind, 'first'), (kind, 'second')]+[('name', 'inside')]*2 if names else [(kind, 'first'), (kind, 'second')])
        w.do('H', 0).do('X', 1).do('CX', 0, 1)               # one left, one right, and nobody can say which
        if kind == 'fermion':
            w.do('Z', 0)
        if names:
            w.do('CX', 0, 2).do('CX', 1, 3)
        w.do('H', 0).do('H', 1)                              # the half mirror
        saw[kind, names] = chance_of_one(w.ask({0: 'Z', 1: 'Z'}))
    want = {('boson', 0): NOTHING, ('fermion', 0): (1, 0, 0), ('boson', 1): HALF, ('fermion', 1): HALF}
    tell(10, 'two identical particles at a half mirror, chance of different sides', saw == want,
         'boson %s, fermion %s; with names inside the world %s and %s' % tuple(show(saw[k]) for k in (('boson', 0), ('fermion', 0), ('boson', 1), ('fermion', 1))))


BACK = {'T': 'Td', 'Td': 'T', 'S': 'Sd', 'Sd': 'S'}


def reverse():
    r = random.Random(3)
    w = World([('particle', 'place %d' % i) for i in range(5)])
    birth, tags = w.state(), list(w.pid)
    for _ in range(40):
        g = r.choice(('H', 'T', 'S', 'CX', 'CZ', 'X'))
        w.do(g, *r.sample(range(5), 2 if g[0] == 'C' else 1))
    middle = w.state()
    for g, *q in reversed(w.gates[:]):
        w.do(BACK.get(g, g), *q)
    s, h = frames.play(5, w.gates)
    one = s[0]
    ok = all(x == (0, 0, 0, 0) for x in s[1:]) and one[1:] == (0, 0, 0) and one[0]**2 == 1 << h
    tell(11, '40 frames forward, 40 frames back', ok and middle != birth and w.pid != tags, 'the birth state again, exactly; the chain has %d frames and is not undone' % len(w.gates))


def main():
    strangers()
    bell()
    ways()
    faint()
    twins()
    reverse()
    print('RESULT|predictions=11|held=%d|numbers=whole|json=0' % sum(DONE))
    if len(sys.argv) > 1:
        w = World([('electron', '#010203'), ('electron', '#040506'), ('stranger', '#070809')])
        for g in (('H', 0), ('CX', 0, 1), ('T', 1), ('H', 2), ('S', 0), ('H', 1), ('CX', 0, 1), ('H', 0)):
            w.do(*g)
        Path(sys.argv[1]).write_bytes(w.text().encode())
    return all(DONE)


if __name__ == '__main__':
    sys.exit(0 if main() else 1)
