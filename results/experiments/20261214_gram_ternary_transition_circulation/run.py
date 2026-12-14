from itertools import product,pairwise
from collections import Counter,defaultdict
import json

def parse(w):
    f=0; first=0
    for k,(a,b) in enumerate(pairwise(w),2):
        f+=(0,1,-1)[(b-a)%3]
        if b==w[0]:
            assert f%3==0
            first=first or k
            if f:return k,int(f>0)*2-1,first
    return 0,0,first
def main():
    stats=Counter();P=set()
    for w in product(range(3),repeat=8):
        k,s,q=parse(w);stats['words']+=1
        stats['closes']+=k>0
        stats['neutral_earlier_return']+=0<q<k
        stats['return_without_close']+=k==0 and q>0
        assert parse(tuple((x+1)%3 for x in w))==(k,s,q)
        assert parse(tuple((-x)%3 for x in w))==(k,-s,q)
        for i in range(1,9):
            c,d,r=parse(w[:i]); assert (c,d)==((k,s) if 0<k<=i else (0,0))
        if k:P.add(w[:k])
    summary={}
    for extended in (False,True):
        groups=defaultdict(dict)
        for w in sorted(P):
            k,s,q=parse(w);assert k==len(w)
            base=(k,w[0],w[-1],*(w.count(x) for x in range(3)))
            U=Counter(tuple(sorted((a,b))) for a,b in pairwise(w))
            t=base+tuple(sorted(U.items())) if extended else base
            groups[t].setdefault(s,w)
        mixtures=[d for d in groups.values() if len(d)>1]
        summary[str(extended)]=dict(classes=len(groups),mixed=len(mixtures),example=mixtures[0] if mixtures else None)
    print(json.dumps(dict(metrics=dict(stats),unique_prefixes=len(P),controls=summary),indent=2))
if __name__=="__main__":main()
