"""First disagreement of diameter witnesses under two geometric norms."""
import itertools,json
from functools import lru_cache

@lru_cache(None)
def endpoint(w,other="L1"):
    xy=[(0,0)]
    for j in w:
        x,y=xy[-1];xy.append((x+(1 if j>=2 else -1),y+(1 if j in (0,3) else -1)))
    a=b=-1;e=set();f=set()
    for i,(x,y) in enumerate(xy):
        for j,(u,v) in enumerate(xy[i+1:],i+1):
            dx,dy=abs(x-u),abs(y-v);m=dx*dx+dy*dy;t=dx+dy if other=="L1" else max(dx,dy)
            if m>a:a=m;e={(i,j)}
            elif m==a:e.add((i,j))
            if t>b:b=t;f={(i,j)}
            elif t==b:f.add((i,j))
    return frozenset(e),frozenset(f),a,b
def event(w,other="L1"):
    prior=False
    for i in range(3,len(w)+1):
        a,b,_,_=endpoint(w[:i],other)
        common=bool(a&b)
        if i>=4 and prior and not common:return i,len(a),len(b),sum(q==i for p,q in a),sum(q==i for p,q in b)
        prior=common
    return (0,0,0,0,0)
def run():
    hist=[0]*9;controls=hist.copy();lead={};ex=None;neg={}
    for w in itertools.product(range(4),repeat=8):
        r=event(w);i,a,b,p,q=r;hist[i]+=1;controls[event(w,"Linf")[0]]+=1
        sig=tuple(sorted(w))
        if i:
            k="both" if p and q else "l2" if p else "l1" if q else "neither";lead[k]=lead.get(k,0)+1
            if ex is None and sig in neg:ex=dict(w=w,contrast=neg[sig],event=r,left=[sorted(endpoint(w[:i-1])[0]),sorted(endpoint(w[:i-1])[1])],right=[sorted(endpoint(w[:i])[0]),sorted(endpoint(w[:i])[1])])
        else:neg[sig]=w
    print(json.dumps(dict(main=hist,linf=controls,new_endpoint=lead,example=ex),sort_keys=True,indent=2))
if __name__=="__main__":run()
