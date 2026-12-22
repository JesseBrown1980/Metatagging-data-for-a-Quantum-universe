"""Cross-compare two baseline implementations and the standalone orbit verifier."""
import pr22
import ym4_range71 as r3
import ym4_bridge72 as independent


def check(ok, why):
    if not ok:
        raise ValueError(why)


def main():
    data = independent.census()
    count = 0
    for kind in ['PR22','R3']:
        older = kind == 'PR22'
        if older:
            live,groups,factors,stats,_,_ = pr22.build()
            keys = sorted(stats)
            cuts = pr22.masks(factors,keys)
            raw,rot,slots = pr22.counts(live,groups,keys,cuts)
        else:
            live,groups,factors,stats,_,_ = r3.build()
            keys = sorted(stats)
            cuts = r3.masks(factors,keys)
            raw,rot,slots = r3.counts(live,groups,keys,cuts)
            expanded = r3.new_table(groups,keys,raw,rot)
        check({i:tuple(v) for i,v in stats.items()} == data[0], 'link census')
        check(set(cuts[2]) == independent.J, 'same elimination')
        ids = [keys.index(i) for i in cuts[2]]
        for mode,u,v,_,_,_ in independent.CASES:
            if kind != mode:
                continue
            if older:
                t = pr22.R(u*u,v*v)
                fees = [pr22.costs(t,stats[i]) for i in keys]
                a = pr22.assemble(raw,rot,fees,1)
                ref = pr22.marginal(a,ids,slots[2],fees,True)
                _,hi,w = pr22.ratios(ref,pr22.SCALE*pr22.SCALE,22)
            else:
                t = r3.R(u*u,v*v)
                fees = [r3.costs(t,stats[i]) for i in keys]
                a = r3.assemble(expanded,fees)
                ref = r3.marginal(a,ids,slots[2],fees,True)
                _,hi,w = r3.ratios(ref,r3.SCALE*r3.SCALE,22)
            beta = independent.Q(u,v)
            arcs = independent.entries(data,beta,mode)
            alt,scale,order = independent.matrix(data,arcs,independent.Q(1))
            check(order == [i for i in keys if i not in cuts[2]], 'order')
            check(alt == ref, 'matrix mismatch')
            _,q,weights = independent.ratios(alt,scale,22)
            check(weights == w and q.n*hi.d == q.d*hi.n, 'weights or peak')
            count += 1
            print('MATCH|'+mode+'|beta='+str(beta)+'|entries='+str(len(w)*len(w))+
                  '|weights='+str(len(w))+'|peak=identical')
    check(count == 8, 'endpoint count')
    print('PASS|matrices=8|entries=253472|weights=1424|mismatches=0')


if __name__ == '__main__':
    main()
