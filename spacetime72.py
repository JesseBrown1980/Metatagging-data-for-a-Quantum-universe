"""Independent physical-link action with factor-centered, signed time offsets.

The 8-period site enumeration comes from the reference implementation.
At displacement four, reducing a pair's relative time modulo eight is
ambiguous. Lift both endpoints relative to their factor center instead.
"""
from collections import Counter
import pr22
import ym4_range71 as r3
import ym4_bridge72 as orbit


def check(ok, name):
    if not ok:
        raise ValueError(name)


def delta(e, center):
    t = (e[0][3]-center[0][3]+4)%8-4
    check(-2 <= t <= 2, 'center radius')
    return t


def apply(live,groups,fees,weights,z,improve):
    # Split z^(time(f)-time(e)) between input and output of this factor.
    p, q = z.n, z.d
    phase = {d:orbit.pow_nat(p,2+d)*orbit.pow_nat(q,2-d) for d in range(-2,3)}
    answer = dict.fromkeys(weights,0)
    for center,arms in live.items():
        costs = 6-len(arms)
        x = {e:delta(e,center) for arm in arms for e in arm}
        w = {e:weights[e]*phase[x[e]] for e in x}
        branch_sum = [sum(w[e] for e in arm) for arm in arms]
        total = sum(branch_sum)
        marked = [improve and any(pr22.label(e) in pr22.TARGET for e in arm) for arm in arms]
        marked_sum = sum(t for flag,t in zip(marked,branch_sum) if flag)
        for arm,subtotal,hit in zip(arms,branch_sum,marked):
            for e in arm:
                c = fees[e]
                near, far = subtotal-w[e], total-subtotal
                if pr22.label(e) in pr22.TARGET:
                    v = c[costs]*near + c[2]*far
                elif hit:
                    v = c[6+costs]*near + c[8+costs]*far
                else:
                    v = c[costs]*near + c[2]*(far-marked_sum) + c[8+costs]*marked_sum
                answer[e] += phase[-x[e]]*v
    for center,branches in groups.items():
        many = Counter(e for b in branches for e in b[0][3:])
        single = Counter(e for b in branches for word in b for e in word[:3])
        x = {e:delta(e,center) for e in set(many)|set(single)}
        w = {e:weights[e]*phase[x[e]] for e in x}
        all_i = sum(single[e]*w[e] for e in single)
        all_c = sum(many[e]*w[e] for e in many)
        for branch in branches:
            pair = branch[0][3:]
            comp = sum(w[e] for e in pair)
            raw = sum(w[e] for word in branch for e in word[:3])
            for e in pair:
                c = fees[e]
                v = c[12]*(comp-w[e]) + c[5]*raw
                v += c[10]*(all_i-raw-single[e]*w[e])
                v += c[11]*(all_c-comp-(many[e]-1)*w[e])
                answer[e] += phase[-x[e]]*v
            for word in branch:
                staple = sum(w[e] for e in word[:3])
                for e in word[:3]:
                    c = fees[e]
                    v = c[3]*(raw-w[e]) + c[5]*(staple-w[e]+comp)
                    v += c[4]*(all_i-raw-(single[e]-1)*w[e])
                    v += c[10]*(all_c-comp-many[e]*w[e])
                    answer[e] += phase[-x[e]]*v
    return answer


def main():
    live,groups,factors,stat,_,_ = pr22.build()
    types = {e:pr22.label(e) for f in factors.values() for e in f}
    check(len(types) == 11648, 'physical size')
    data = orbit.census()
    ntests = 0
    for mode,u,v,_,p,q in orbit.CASES:
        physical = {}
        for key,rec in stat.items():
            if mode == 'PR22':
                c = pr22.costs(pr22.R(u*u,v*v),rec)
                c.extend([5*c[4],25*c[4],25*c[3]+5*c[5]])
            else:
                c = r3.costs(r3.R(u*u,v*v),rec)
            physical[key] = c
        fees = {e:physical[k] for e,k in types.items()}
        beta = orbit.Q(u,v)
        arcs = orbit.entries(data,beta,mode)
        for n,d in [(p,q),(q,p)]:
            z = orbit.Q(n,d)
            m,den,keys = orbit.matrix(data,arcs,z)
            _,hi,weights = orbit.ratios(m,den,30)
            bytype = dict(zip(keys,weights))
            expected = dict(zip(keys,pr22.multiply(m,weights)))
            scale = pr22.SCALE*orbit.pow_nat(n*d,4)
            check(scale*scale == den and hi<1,'positive margin')
            initial = {e:bytype.get(k,0) for e,k in types.items()}
            first = apply(live,groups,fees,initial,z,True)
            hidden = {e:0 if initial[e] else first[e] for e in initial}
            second = apply(live,groups,fees,hidden,z,False)
            count = 0
            for e,k in types.items():
                if initial[e]:
                    actual = scale*first[e] + second[e]
                    check(actual == expected[k], 'physical shifted action')
                    check(actual < den*initial[e], 'strict row bound')
                    count += 1
            check(count == 11392, 'survivor count')
            ntests += count
            print('PHYSICAL_TIME|'+mode+'|beta='+str(beta)+'|z='+str(z)+'|checked='+str(count))
    check(ntests == 182272,'total')
    print('PASS|physical_time_rows='+str(ntests)+'|mismatches=0')


if __name__ == '__main__':
    main()
