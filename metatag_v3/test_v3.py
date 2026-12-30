#!/usr/bin/env python3
"""Tests of metatag v3: the experiments, the outside reader, forged files, and damaged engines.  Whole numbers only; no packages.
usage: test_v3.py"""
import hashlib
import random
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HOME = Path(__file__).resolve().parent
RESULT = []


def tell(what, ok, saw=''):
    RESULT.append(ok)
    print('%-4s %-78s %s' % ('OK' if ok else 'NO', what, saw), flush=True)


def run(*a, home=HOME):
    r = subprocess.run([sys.executable, '-B', '-X', 'utf8', *map(str, a)], cwd=home, capture_output=True, text=True, encoding='utf-8')
    return r.returncode, r.stdout.replace('\r\n', '\n')


def sha(x):
    return hashlib.sha256(x.encode()).hexdigest()[:16]


def sealed(lines):
    """a forger who knows the format and makes every seal and every chain of frames right again"""
    out, start, prev = [], 0, '0'*16
    for x in lines:
        if x.startswith('FRAME|'):
            start = len(out)
            x = '|'.join('prev='+prev if p.startswith('prev=') else p for p in x.split('|'))
        if x.startswith('SEAL|'):
            prev = sha('\n'.join(out[start:]))
            x = '|'.join('hash='+prev if p.startswith('hash=') else p for p in x.split('|'))
        out.append(x)
    return out


def main():
    box = Path(tempfile.mkdtemp())
    code, out = run('experiments.py', box/'a.hbp')
    want = (HOME/'EXPECTED.txt').read_bytes().decode().replace('\r\n', '\n')
    tell('the eleven experiments, text equal to EXPECTED.txt', code == 0 and out == want, out.split('\n')[-2])
    text = (box/'a.hbp').read_bytes()
    tell('the lives of the demonstration world equal LIVES.hbp', text == (HOME/'LIVES.hbp').read_bytes().replace(b'\r\n', b'\n'))
    code, out = run('check_lives.py', box/'a.hbp')
    tell('outside reader', code == 0 and 'verdict=PASS' in out, out.strip())

    lines, r = text.decode().split('\n')[:-1], random.Random(7)

    def caught(new, *last):
        (box/'b.hbp').write_bytes(('\n'.join(new)+'\n').encode())
        return run('check_lives.py', box/'b.hbp', *last)[0] != 0
    n = 0
    for i, x in enumerate(lines):
        j = r.randrange(len(x.split('|json')[0]))
        y = x[:j]+('0' if x[j] != '0' else '1')+x[j+1:]
        n += caught(lines[:i]+[y]+lines[i+1:])
    tell('one letter changed, once in every line', n == len(lines), '%d of %d caught' % (n, len(lines)))
    n = sum(caught(lines[:i]+lines[i+1:]) for i in range(len(lines)))
    tell('one line taken out', n == len(lines), '%d of %d caught' % (n, len(lines)))

    def forge(a, b, where):
        i = [k for k, x in enumerate(lines) if a in x][where]
        return sealed(lines[:i]+[lines[i].replace(a, b, 1)]+lines[i+1:])
    tell('control: the forger alone, nothing changed, is accepted', not caught(sealed(lines)))
    forged = {'a particle is said to have a state of its own when it shares one': forge('D7=SHARED', 'D7=OWN', 0),
              'a particle is said to share a state when it has its own': forge('D7=OWN', 'D7=SHARED', 5),
              'another state': forge('state=', 'state=0', 4),
              'the two sides of a meeting are swapped': [x.replace('side=1', 'side=9').replace('side=2', 'side=1').replace('side=9', 'side=2') for x in lines],
              'another birth place': forge('#040506', '#040507', 0),
              'a life that starts from another PID': forge('|D28='+lines[2].split('D16=')[1][:16], '|D28='+'f'*16, 0)}
    forged['the two sides of a meeting are swapped'] = sealed(forged['the two sides of a meeting are swapped'])
    for what, new in forged.items():
        tell('forged with all seals made right again: '+what, caught(new), 'caught')

    # Exercise the data model as well as the reproduced amplitudes.
    def check_text(data):
        (box/'case.hbp').write_bytes(data)
        return run('check_lives.py', box/'case.hbp')
    for label, data in [('empty input', b''), ('unfinished extra record', text+b'LIFE|D1=')]:
        status, answer = check_text(data)
        tell(label+' is refused', status == 1 and 'verdict=FAIL' in answer)
    status, answer = check_text(text.removesuffix(b'\n'))
    tell('the last complete line needs no trailing newline', status == 0 and 'verdict=PASS' in answer)
    cases = (
        ('wrong life frame', 'D20=001', 'D20=999', 1),
        ('wrong birth frame', 'D20=0|D28=NONE', 'D20=1|D28=NONE', 0),
        ('wrong birth operation', 'D2=BORN', 'D2=H', 0),
        ('invalid shared state label', 'D7=SHARED', 'D7=UNKNOWN', 0),
        ('duplicate side', 'side=1', 'side=1|side=1', 0),
        ('invalid life record', 'LIFE|', 'OTHER|', 0),
        ('engine changes during replay', 'D29='+lines[0].split('D29=')[1][:16], 'D29='+'0'*16, 1),
    )
    for label, old, new, index in cases:
        data = ('\n'.join(forge(old, new, index))+'\n').encode()
        status, answer = check_text(data)
        tell(label+' is refused', status == 1 and 'verdict=FAIL' in answer)

    # At gate 82 a mean has denominator 2^21. Squaring it used to require a negative shift.
    from tags import World
    pair = World([('particle', 'first'), ('particle', 'second')])
    for _ in range(41):
        pair.do('H', 0).do('T', 0)
    own = pair.own(0) == pair.own(1) == 'OWN'
    pair.do('CX', 0, 1)
    status, answer = check_text(pair.text().encode())
    tell('exact long circuit, before and after coupling', own and pair.own(0) == pair.own(1) == 'SHARED'
         and status == 0 and 'frames=83|' in answer and 'verdict=PASS' in answer)

    short = lines[:max(i for i, x in enumerate(lines) if x.startswith('FRAME'))]
    last = lines[-1].split('hash=')[1][:16]
    tell('the last frame is cut off: the file alone cannot show it', not caught(short), 'accepted, as expected')
    tell('the same, with the last hash kept outside the file', caught(short, last) and not caught(lines, last), 'caught')

    damage = (('methods/frames.py', "'T': 1, 'S': 2", "'T': 7, 'S': 2"), ('methods/frames.py', 'add(s[i], s[i | a]), sub(s[i], s[i | a])', 'add(s[i], s[i | a]), add(s[i], s[i | a])'),
              ('methods/lives.py', 'e+4*one', 'e'), ('methods/lives.py', 'w ^= one << q[1]', 'w |= one << q[1]'),
              ('methods/backward.py', "turn(c, 6 if g == 'T' else 2)", "turn(c, 2 if g == 'T' else 6)"), ('methods/backward.py', '(a if z & b else 0), c)', '0, c)'))
    for i, (f, a, b) in enumerate(damage):
        d = box/('d%d' % i)
        shutil.copytree(HOME, d)
        s = (d/f).read_text()
        if s.count(a) != 1:
            raise ValueError('damage %d does not fit' % i)
        (d/f).write_bytes(s.replace(a, b).encode())
        r_ = subprocess.run([sys.executable, '-B', 'experiments.py'], cwd=d, capture_output=True, text=True)
        tell('damaged engine %s: %s' % (f[8:], b[:44]), r_.returncode != 0, 'the other two disagree' if 'do not agree' in r_.stderr else 'a result changed' if r_.returncode else '')
    shutil.rmtree(box)
    print('TEST|checks=%d|passed=%d|json=0' % (len(RESULT), sum(RESULT)))
    return all(RESULT)


if __name__ == '__main__':
    sys.exit(0 if main() else 1)
