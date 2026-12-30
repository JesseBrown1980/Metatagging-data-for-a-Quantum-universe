#!/usr/bin/env python3
"""The outside reader of a file of lives.  It shares no line with tags.py.  It checks every chain (frame to frame and PID to PID), that both sides of a
meeting tell the same story, and then plays the whole world again **from the tags alone**, with its own small engine, and compares every state and
every OWN / SHARED.  usage: check_lives.py LIVES.hbp [last hash, kept somewhere else]"""
import hashlib
import sys
from pathlib import Path

PHASE = {'T': 1, 'S': 2, 'Z': 4, 'Sd': 6, 'Td': 7}
FIELDS = {
    'FRAME': {'D20', 'D2', 'state', 'prev', 'D29', 'json'},
    'BIRTH': {'D1', 'kind', 'place', 'D16', 'D20', 'D28', 'json'},
    'LIFE': {'D1', 'D2', 'side', 'D3', 'D7', 'D16', 'D20', 'D28', 'json'},
    'SEAL': {'D20', 'hash', 'json'},
}


def parse(line):
    kind, *fields = line.split('|')
    data = dict(field.split('=', 1) for field in fields)
    if len(data) != len(fields) or data.keys() != FIELDS.get(kind) or data['json'] != '0':
        raise ValueError('invalid or duplicate fields in ' + kind)
    return kind, data


def h(x):
    return hashlib.sha256(x.encode()).hexdigest()[:16]


def eighth(v, e):
    """v = [v0, v1, v2, v3] times w^e"""
    e %= 8
    return tuple((1 if (i-e) % 8 < 4 else -1)*v[(i-e) % 4] for i in range(4))


def step(world, gate, who):
    new = {}
    for bits, v in world.items():
        out = [(bits, v)]
        if gate == 'H':
            one = bits[who[0]]
            out = [(bits[:who[0]]+(b,)+bits[who[0]+1:], eighth(v, 4*(one & b))) for b in (0, 1)]
        elif gate in ('X', 'CX'):
            t = who[-1]
            if gate == 'X' or bits[who[0]]:
                out = [(bits[:t]+(1-bits[t],)+bits[t+1:], v)]
        elif gate == 'CZ':
            out = [(bits, eighth(v, 4*(bits[who[0]] & bits[who[1]])))]
        elif gate in PHASE:
            out = [(bits, eighth(v, PHASE[gate]*bits[who[0]]))]
        else:
            raise ValueError('gate '+gate)
        for b, x in out:
            new[b] = tuple(p+q for p, q in zip(new.get(b, (0, 0, 0, 0)), x))
    return {b: v for b, v in new.items() if any(v)}


def times(x, y):
    """x times the mirror image of y"""
    r = [0]*8
    for i, a in enumerate(x):
        for j, b in enumerate(y):
            r[(i-j) % 8] += a*b
    return [r[i]-r[i+4] for i in range(4)]


def alone(world, i, forks):
    """a particle has a state of its own exactly if the 2 x 2 table of its sums has determinant 0"""
    t = [[[0]*4 for _ in (0, 1)] for _ in (0, 1)]
    for b, v in world.items():
        for c in (0, 1):
            u = world.get(b[:i]+(c,)+b[i+1:])
            if u:
                t[b[i]][c] = [p+q for p, q in zip(t[b[i]][c], times(v, u))]
    p, q = times(t[0][0], t[1][1]), times(t[0][1], t[0][1])
    return p == q


def main(path, last=None):
    text = Path(path).read_text(encoding='utf-8')
    if not text:
        raise ValueError('empty history')
    lines = text.removesuffix('\n').split('\n')
    rows = [parse(line) for line in lines]
    prev, frame, name, pid, world, forks, start = '0'*16, 0, [], {}, None, 0, 0

    def need(ok, what):
        if not ok:
            raise ValueError('frame %d: %s' % (frame, what))
    lives = 0
    while start < len(rows):
        end = next((i for i in range(start, len(rows)) if rows[i][0] == 'SEAL'), None)
        need(end is not None, 'no seal')
        head, body = rows[start][1], rows[start+1:end]
        need(rows[start][0] == 'FRAME' and head['prev'] == prev and head['D20'] == '%03d' % frame, 'chain of the frames')
        version = head['D29']
        need(len(version) == 16 and all(c in '0123456789abcdef' for c in version)
             and version == rows[0][1]['D29'], 'inconsistent engine version')
        prev = h('\n'.join(lines[start:end]))
        need(lines[end] == 'SEAL|D20=%03d|hash=%s|json=0' % (frame, prev), 'seal')
        if frame == 0:
            need(head['D2'] == 'BORN' and body, 'missing birth records')
            for i, (kind, t) in enumerate(body):
                need(t['D20'] == '0', 'birth frame')
                need(kind == 'BIRTH' and t['D1'] == h('BIRTH|%s|%s|%d' % (t['kind'], t['place'], i)) and t['D28'] == 'NONE' and t['D16'] == h('PID|%s|0|BORN|0|NONE|NONE' % t['D1']), 'birth')
                name.append(t['D1'])
                pid[t['D1']] = t['D16']
            need(len(set(name)) == len(name), 'two particles with one name')
            world = {(0,)*len(name): (1, 0, 0, 0)}
        else:
            need(all(kind == 'LIFE' and t['D20'] == head['D20'] and t['side'] in ('0', '1', '2')
                     for kind, t in body), 'life record or frame number')
            need([t['D1'] for _, t in body] == name, 'somebody is missing')
            act = sorted((int(t['side']), i) for i, (_, t) in enumerate(body) if t['side'] != '0')
            need([s for s, _ in act] == list(range(1, 1+(2 if head['D2'][0] == 'C' else 1))), 'who acted')
            for i, (_, t) in enumerate(body):
                partner = [name[j] for _, j in act if j != i] if t['side'] != '0' and len(act) == 2 else []
                need(t['D3'] == (partner[0] if partner else 'NONE') and t['D2'] == (head['D2'] if t['side'] != '0' else 'REST'), 'the two sides of a meeting')
                need(t['D28'] == pid[t['D1']] and t['D16'] == h('PID|%s|%d|%s|%s|%s|%s' % (t['D1'], frame, t['D2'], t['side'], t['D3'], t['D28'])), 'chain of a life')
                pid[t['D1']] = t['D16']
                lives += 1
            world = step(world, head['D2'], [i for _, i in act])
            forks += head['D2'] == 'H'
            for i, (_, t) in enumerate(body):
                expected = 'OWN' if alone(world, i, forks) else 'SHARED'
                need(t['D7'] == expected, 'own state of '+t['D1'])
        full = [world.get(tuple(i >> j & 1 for j in range(len(name))), (0, 0, 0, 0)) for i in range(1 << len(name))]
        need(head['state'] == h('%d|%s' % (forks, full)), 'state')
        start, frame = end+1, frame+1
    need(last in (None, prev), 'the last hash is not the one kept outside')
    print('LIVES|particles=%d|frames=%d|links=%d|world_rebuilt_from_the_tags=YES|hash=%s|verdict=PASS|json=0' % (len(name), frame-1, lives, prev))


if __name__ == '__main__':
    try:
        main(*sys.argv[1:3])
    except (ValueError, KeyError, IndexError, StopIteration) as x:
        print('LIVES|verdict=FAIL|why=%s|json=0' % x)
        sys.exit(1)
