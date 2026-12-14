from itertools import product
import json

def compare(w,k):
    lo,hi=0,k
    min_s=max_s=s=0
    hit=None
    for i,x in enumerate(w,1):
        lo=max(0,min(k,lo+x));hi=max(0,min(k,hi+x))
        s+=x;min_s=min(min_s,s);max_s=max(max_s,s)
        assert hi-lo==max(0,k-(max_s-min_s))
        if lo==hi and hit is None:
            marker=k if s==max_s else 0
            assert max_s-min_s==k and marker==lo
            hit=(i,lo)
    return hit,lo,max_s-min_s

def run():
    out={}
    for k in (2,4,6):
        group={};coll=None;n=0;states=0
        for w in product((-1,1),repeat=12):
            b,v,r=compare(w,k)
            states+=len(w)
            if b is None:continue
            n+=1
            g=(b,r,sum(w),w[-1])
            if g in group and group[g][0]!=v and coll is None:
                coll={'witness_key':g,'first':group[g],'second':(v,w)}
            group[g]=(v,w)
        out[k]=dict(words=4096,checked_prefixes=states,sync_words=n,terminal_collision=coll)
    return out
if __name__=='__main__':print(json.dumps(run(),indent=2))
