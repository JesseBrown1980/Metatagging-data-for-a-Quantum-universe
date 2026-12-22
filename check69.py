"""Second arithmetic route using the unchanged rank-2 counter and saved vectors."""
import contextlib
import hashlib
import io
from pathlib import Path
import subprocess
import sys

ROOT=Path(__file__).resolve().parent


def check(flag,why):
    if not flag:
        raise ValueError(why)


def replay(name, args, expected):
    for flags in ([],['-O']):
        text=subprocess.check_output([sys.executable,'-I','-B',*flags,str(ROOT/name),*args])
        check(text==(ROOT/expected).read_bytes(),name+' output')


def independent_rows():
    original=ROOT/'ym4_rank2.py'
    check(hashlib.sha256(original.read_bytes()).hexdigest()==
          '8d493539b858d43a3a55765fd1e81943629e8304c16ffdde114391a8caaf127a','source')
    sys.path.insert(0,str(ROOT))
    import ym4_rank2 as base
    Q=base.Q
    with contextlib.redirect_stdout(io.StringIO()):
        M, labels=base.assemble_counts()
        base.torus_recount(M,labels)
    old=[]
    for a,m,h in labels:
        edge=base.rep(a,h),m
        old.append(base.stencil(edge)[2])
    source=(ROOT/'YM4-followup69-weights.hbp').read_text().splitlines()
    for beta,goal in [(Q(13,40),991023850),(Q(163,500),998186767)]:
        tag='beta='+str(beta)
        weights={}
        for line in source:
            if line.startswith('WEIGHT|'+tag+'|'):
                _,_,key,value=line.split('|')
                k=tuple(map(int,key.split(',')))
                check(k not in weights,'duplicate')
                weights[k]=int(value)
        check(sorted(weights)==labels and min(weights.values())>0,'labels')
        t=beta*beta
        # A different expression for each ceiling. In the old formula
        # use the old oscillation times the square of the T-ratio.
        ratio=t*Q(1600,169)
        terms=[t*Q(57736,200000)*v for v in (base.N(5,t),base.N(4,t),base.F)]
        terms.extend(t*t*Q(1,3)*v for v in (base.H,base.C,25*base.C))
        results=[]
        for lab,row,w in zip(labels,M,old):
            sums=[sum(z[k]*weights[j] for z,j in zip(row,labels)) for k in range(6)]
            val=0
            omega=w*ratio*ratio
            for term,total in zip(terms,sums):
                n=term.n*omega.d*base.UNIT
                d=term.d*(omega.d-omega.n)
                check(d>0,'oscillation domain')
                val+=total*((n+d-1)//d)
            results.append(Q(val,base.UNIT*weights[lab]))
        peak=max(results)
        check(peak.up(1000000000)==goal,'independent rows')
        rec,=[line for line in source if line.startswith('MATRIX|'+tag+'|local=1|')]
        check('|hi='+str(peak)+'|' in rec,'exact quotient')
        print('CROSS_CHECK|'+tag+'|rows=182|peak='+str(peak))


def controls():
    path=ROOT/'ym4_followup69.py'
    source=path.read_text()
    for pattern,replacement,reason in [
        ('scores[i][d] += 67','scores[i][d] += 66','row and load'),
        ('add(i,j,5)','pass','rank 2 table fingerprint'),
        ('if i!=j:', 'if label(i)!=label(j):','rank 2 table fingerprint'),
        ('if max(column) == 1:', 'if max(column) <= 2:', 'candidates'),
        ('H, C = R(17,20), R(251,1000), R(69,1000)',
         'H, C = R(17,20), R(251,1000), R(68,1000)','self'),
        ('a,b=tail_poly(169)','a,b=tail_poly(180)','polynomial sufficient condition')]:
        check(source.count(pattern)==1,'mutation not unique')
        result=subprocess.run([sys.executable,'-I','-B','-O','-'],
            input=source.replace(pattern,replacement),text=True,capture_output=True)
        check(result.returncode!=0 and result.stderr.splitlines()[-1]=='ValueError: '+reason,
              'wrong mutation response '+reason)
    print('CONTROLS|six_mutations_rejected=YES')


if __name__=='__main__':
    replay('ym4_projection_lift.py',[], 'YM4-projection-lift.hbp')
    replay('ym4_followup69.py',[], 'YM4-followup69.hbp')
    replay('ym4_followup69.py',['--weights'],'YM4-followup69-weights.hbp')
    independent_rows()
    controls()
    print('PASS|replay=ordinary_and_optimized|analysis=WRITTEN')
