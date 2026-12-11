"""Reconcile retrospective cut positions and the first visible token clock."""
import itertools,json
from collections import Counter
from research.trame_parallel.gram_deferred_lexicon_availability import DEFAULT,parse,learn

def independent(x,entries):
    words={tuple(w) for w in entries}|{(i,) for i in range(4)}
    p=0;z=0;r=[]
    while p<len(x):
        best=1;seen=0
        for n in range(1,len(x)-p+1):
            w=x[p:p+n]
            if w in words:best=n
            if not any(len(v)>n and v[:n]==w for v in words):
                seen=p+n
                break
        if not seen:break
        z=max(z,seen)
        r.append((p,p+best,z,x[p:p+best]))
        p+=best
    return tuple(r)
def run():
    variants={"fixture":DEFAULT,"no_short_prefix":((0,1,2),(2,2,1),(3,3,0))}
    out={}
    for name,d in variants.items():
        falls=Counter(); delays=Counter();s=0
        for w in itertools.product(range(4),repeat=8):
            a=independent(w,d);assert a==parse(w,d)
            delays.update(z[2]-z[1] for z in a)
            for t in range(1,8):
                visible=[z for z in a if z[2]<=t];retro=[z for z in a if z[1]<=t]
                if visible!=retro:falls[t]+=1
                s+=1
        out[name]=dict(cases=s,wrong_at_origin=sum(falls.values()),delay=delays,by_origin=falls)
    a=parse((0,1,0),variants["no_short_prefix"])
    assert a[0]==(0,1,3,(0,)) and a[1]==(1,2,3,(1,))
    assert learn([(0,1)]*10)[0]==(0,1) and learn([(0,),(1,)],k2=2)==()
    print(json.dumps(dict(metrics=out,fixture_two_delay=a),sort_keys=True,indent=2))
if __name__=="__main__":run()
