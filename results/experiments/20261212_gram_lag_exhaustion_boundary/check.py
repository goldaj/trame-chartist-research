from itertools import product
from collections import Counter
import json

def online(a,b,moving=False):
    prev=None
    n=m=both=0
    expired=None
    for i,(x,y) in enumerate(zip(a,b)):
        if x is None or y is None:
            prev=None;n=m=both=0;expired=None
            continue
        if prev is None:
            prev=x
            continue
        p,q=x!=y,prev!=y
        n+=p;m+=q;both+=p and q
        if expired is None and (n>=2 or m>=2):
            expired=(n>=2,m>=2)
        if ((both>=2) if moving else (n>=2 and m>=2)):
            yield i,expired
            prev=None;n=m=both=0;expired=None
        else:prev=x

def reference(a,b):
    return next((i for i in range(1,len(a))
        if min(sum(a[j]!=b[j] for j in range(1,i+1)),
               sum(a[j-1]!=b[j] for j in range(1,i+1)))>=2),None)

def main():
    stats=Counter();seen={};collision=None
    for a in product((0,1),repeat=6):
        for b in product((0,1),repeat=6):
            r=list(online(a,b));t=next(iter(r),(None,None))[0]
            m=next(online(a,b,True),(None,None))[0]
            assert t==reference(a,b)
            assert m is None or (t is not None and t<=m)
            assert list(online(a[:4],b[:4]))==[x for x in r if x[0]<4]
            stats['fixed_closed']+=t is not None
            stats['moving_closed']+=m is not None
            stats['fixed_only']+=t is not None and m is None
            if t is not None:stats['first_age_'+str(t+1)]+=1
            if t is not None:stats['first_expiry_'+str(r[0][1])]+=1
            key=(a[0],b[0],sum(a),sum(b))
            if key in seen and (t is None)!=(seen[key][2] is None) and collision is None:
                collision=(seen[key],(a,b,t))
            seen.setdefault(key,(a,b,t))
    assert collision is not None
    a=(0,1,0,1,0,1);b=(0,0,0,0,0,0)
    assert list(online(a,b)) and not list(online(a[:2]+(None,)+a[3:],b))
    print(json.dumps({"counts":dict(stats),"collision":collision},sort_keys=True))
if __name__=="__main__":
    main()
