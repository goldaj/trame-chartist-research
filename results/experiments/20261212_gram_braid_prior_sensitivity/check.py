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
from fractions import Fraction as F
def votes(x,z):
    numer=[F(0)]*3; den=[0]*3
    for times in product(*(range(a,b+1) for a,b in x)):
        o=[a for a in z if all(times[i]<=times[j] for i,j in zip(a,a[1:]))]
        if not o:continue
        likelihood=F(sum(map(alternating,o)),len(o))
        early=sum(t==a and a<b for t,(a,b) in zip(times,x))
        late=sum(t==b and a<b for t,(a,b) in zip(times,x))
        for i,k in enumerate((1,3**early,3**late)):
            numer[i]+=k*likelihood
            den[i]+=k
    return (F(sum(map(alternating,z)),len(z)),*(p/t for p,t in zip(numer,den)))
def main():
    stats=Counter();wide=F(0);ex=None;soft=None
    for x in product([(a,a+w) for a in range(5) for w in (0,1)],repeat=4):
        z=qualified(x)
        if not z:continue
        v=votes(x,z)
        if len(set(map(alternating,z)))==1:
            assert len(set(v))==1 and v[0] in (0,1)
            stats['certified']+=1;continue
        stats['ambiguous']+=1
        stats['value_diff']+=len(set(v))>1
        stats['hard_diff']+=len(set(p>=F(1,2) for p in v))>1
        stats['strictly_cross']+=min(v)<F(1,2)<max(v)
        if max(v)-min(v)>wide:wide=max(v)-min(v);ex=(x,v)
        if min(v)<F(1,2)<max(v) and soft is None:soft=(x,v)
    print(dict(stats));print('span',wide,ex);print('strict example',soft)
if __name__=='__main__':main()
