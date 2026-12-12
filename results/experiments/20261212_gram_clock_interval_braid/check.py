from itertools import product,combinations
from collections import Counter
M=[tuple(j for j in range(4) if j not in a) for a in combinations(range(4),2)]
def merges():
    for b in M:
        a=[i for i in range(4) if i not in b]
        order=[None]*4
        for seq,slots in (([0,1],a),([2,3],b)):
            for event,idx in zip(seq,slots):order[idx]=event
        yield tuple(order)
ORDERS=list(merges())
def alternating(o):return all((a<2)!=(b<2) for a,b in zip(o,o[1:]))
def earliest(intervals,o):
    t=-1
    for i in o:
        a,b=intervals[i]
        t=max(t,a)
        if t>b:return False
    return True
def brute(intervals,o):
    return any(all(a<=b for a,b in zip(z,z[1:])) for z in product(*(range(intervals[i][0],intervals[i][1]+1) for i in o)))
def qualified(intervals):
    return {o for o in ORDERS if earliest(intervals,o)}
def main():
    stats=Counter(); ex={}
    alphabet=[(a,a+w) for a in range(5) for w in (0,1)]
    for x in product(alphabet,repeat=4):
        stats['all']+=1
        z=qualified(x)
        assert z=={o for o in ORDERS if brute(x,o)}
        if not z:
            stats['ineligible']+=1;continue
        support={alternating(o) for o in z}
        other=qualified(x[2:]+x[:2])
        assert support=={alternating(o) for o in other}
        stats['certified_yes' if support=={True} else 'certified_no' if support=={False} else 'uncertain']+=1
        naive=tuple(sorted(range(4),key=lambda i:(sum(x[i]),i)))
        if naive not in z:
            stats['naive_infeasible']+=1
            if naive in ORDERS:stats['naive_infeasible_despite_internal_order']+=1
            ex.setdefault('infeasible',(x,naive,sorted(z)))
        if alternating(naive) not in support:
            stats['naive_wrong_on_certified']+=1
        if len(support)>1 and alternating(naive):stats['naive_yes_on_uncertain']+=1
        if len(support)>1 and not alternating(naive):stats['naive_no_on_uncertain']+=1
        if len(support)>1:ex.setdefault('uncertain',(x,sorted(z)))
        if support=={True}:ex.setdefault('yes',(x,sorted(z)))
    print(dict(stats));print(ex)
if __name__=='__main__':main()
