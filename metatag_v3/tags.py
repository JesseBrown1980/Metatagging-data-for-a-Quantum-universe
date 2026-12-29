"""A particle with a life.  Its birth name never changes.  In every frame it gets a PID, and each PID points to the one before (slot D28).
The notes stay outside the world: writing them changes no amplitude.  The states come from an exact engine; whole numbers only.
Slots of BEHCS-256: D1 who (birth name), D2 what happened, D3 with whom, D7 own state, D16 PID, D20 frame, D28 came from, D29 version of the engine."""
import hashlib
import sys
from pathlib import Path

HOME = Path(__file__).resolve().parent
sys.path[:0] = [str(HOME), str(HOME/'methods')]
import backward  # noqa: E402
import frames  # noqa: E402
import lives  # noqa: E402

METHODS = (('frames', frames), ('lives', lives), ('backward', backward))
MOST_FORKS = 12                                              # beyond this the sum over all lives is left out
TURN = {'X': (('H',),), 'Y': (('Sd',), ('H',)), 'Z': ()}


def sha(x, n=16):
    return hashlib.sha256(x.encode()).hexdigest()[:n]


VERSION = sha(''.join((HOME/f).read_text().replace('\r\n', '\n') for f in ('ring.py', 'methods/frames.py')))


def row(word, **kv):
    return '|'.join([word]+['%s=%s' % x for x in kv.items()]+['json=0'])


def ask(n, gates, question):
    """exact mean of a product of directions, question = {particle: 'X', 'Y' or 'Z'}; three methods, all must agree"""
    extra = [(g[0], q) for q, d in question.items() for g in TURN[d]]
    mask, all_ = sum(1 << q for q in question), list(gates)+extra
    got = {name: m.expect(n, all_, mask) for name, m in METHODS if name != 'lives' or sum(g[0] == 'H' for g in all_) <= MOST_FORKS}
    if len(set(got.values())) != 1:
        raise ValueError('the methods do not agree: %s' % got)
    return got['frames']


def show(v):
    a, b, k = v
    top = str(a) if not b else ('' if not a else '%d%s' % (a, '+' if b > 0 else ''))+('' if b == 1 else '-' if b == -1 else str(b))+'r2'
    return top if not k else '%s/%d' % (top if not (a and b) else '(%s)' % top, 1 << k)


def minus_product(p, q, r):
    """p - q r for numbers (a + b root 2)/2^k"""
    a, b, k = q[0]*r[0]+2*q[1]*r[1], q[0]*r[1]+q[1]*r[0], q[2]+r[2]
    m = max(k, p[2])
    return frames.value(p[0]*(1 << m-p[2])-a*(1 << m-k), p[1]*(1 << m-p[2])-b*(1 << m-k), m)


class World:
    """particles are born in frame 0; every later frame is one gate"""
    def __init__(self, particles):
        self.n, self.gates, self.rows = len(particles), [], []
        self.head, self.met = '0'*16, [{i} for i in range(self.n)]
        self.name = [sha('BIRTH|%s|%s|%d' % (kind, place, i)) for i, (kind, place) in enumerate(particles)]
        self.pid = [sha('PID|%s|0|BORN|0|NONE|NONE' % x) for x in self.name]
        self.write('BORN', [row('BIRTH', D1=self.name[i], kind=k, place=p, D16=self.pid[i], D20=0, D28='NONE') for i, (k, p) in enumerate(particles)])

    def state(self):
        s, h = frames.play(self.n, self.gates)
        return sha('%d|%s' % (h, s))

    def own(self, i):
        """has the particle a state of its own?  Its arrow (x, y, z) has length 1 exactly if it shares nothing"""
        a = b = 0
        for d in 'XYZ':
            u, v, k = frames.expect(self.n, self.gates+[(g[0], i) for g in TURN[d]], 1 << i)
            k = 40-2*k
            a, b = a+(u*u+2*v*v)*(1 << k), b+2*u*v*(1 << k)
        return 'OWN' if (a, b) == (1 << 40, 0) else 'SHARED'

    def write(self, what, rows):
        frame = len(self.gates)
        body = [row('FRAME', D20='%03d' % frame, D2=what, state=self.state(), prev=self.head, D29=VERSION)]+rows
        self.head = sha('\n'.join(body))
        self.rows += body+[row('SEAL', D20='%03d' % frame, hash=self.head)]

    def do(self, gate, *q):
        self.gates.append((gate, *q))
        frame, rows = len(self.gates), []
        if len(q) == 2:                                      # a meeting: from now on their lives are tied, also through others
            both = self.met[q[0]] | self.met[q[1]]
            for i in both:
                self.met[i] = both
        for i in range(self.n):
            what = gate if i in q else 'REST'
            other = [self.name[j] for j in q if j != i][0] if i in q and len(q) == 2 else 'NONE'
            old, self.pid[i] = self.pid[i], sha('PID|%s|%d|%s|%d|%s|%s' % (self.name[i], frame, what, q.index(i)+1 if i in q else 0, other, self.pid[i]))
            rows.append(row('LIFE', D1=self.name[i], D2=what, side=q.index(i)+1 if i in q else 0, D3=other, D7=self.own(i), D16=self.pid[i], D20='%03d' % frame, D28=old))
        self.write(gate, rows)
        return self

    def ask(self, question):
        return ask(self.n, self.gates, question)

    def tied(self, i, j):
        """the nine connected means <P_i Q_j> - <P_i><Q_j>; all zero: nothing ties the two"""
        return [minus_product(self.ask({i: p, j: q}), self.ask({i: p}), self.ask({j: q})) for p in 'XYZ' for q in 'XYZ']

    def text(self):
        return '\n'.join(self.rows)+'\n'
