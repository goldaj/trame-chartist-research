"""Equal piece count, but no common piecewise-linear approximation."""
from functools import lru_cache
import itertools,json
from collections import Counter
STEP=(-2,-1,1,2)
@lru_cache(None)
def ok(w,mode):
    d=len(w);z=0;q=sum(w);e=[]
    for i,x in enumerate(w[:-1],1):
        z+=x;e.append(abs(z*d-i*q))
    if mode=="peak":return max(e,default=0)<=d
    return 2*sum(e)<=d*(d-1)
@lru_cache(None)
def basis(w,mode):
    if not w:return 0,frozenset({0})
    n=len(w);best=n+1;paths=set()
    for j in range(1,n+1):
        if not ok(w[n-j:],mode):continue
        k,s=basis(w[:n-j],mode);k+=1
        if k<best:best=k;paths=set()
        if k==best:
            bit=(1<<(n-j)) if j<n else 0
            paths.update(v|bit for v in s)
    return best,frozenset(paths)
def event(w,kind="main"):
    prior=False
    for n in range(3,len(w)+1):
        a,u=basis(w[:n],"peak");b,v=basis(w[:n],"area")
        eq=a==b;agree=bool(u&v)
        event=eq and not agree
        if kind=="any":event=not agree
        if kind=="count":event=not eq
        if n>=4 and prior and event:return n,a,b,len(u),len(v)
        prior=agree
    return 0,0,0,0,0
def run():
    h=Counter();c=Counter();x=Counter();lengths=Counter();neg={};ex=None
    for w in itertools.product(STEP,repeat=8):
        n,a,b,k,l=event(w);h[n]+=1;c[event(w,"count")[0]]+=1;x[event(w,"any")[0]]+=1
        u=tuple(sorted(w))
        if n:
            lengths[a]+=1
            if u in neg and ex is None:ex=dict(w=w,contrast=neg[u],event=(n,a,b,k,l),peak=sorted(basis(w[:n],"peak")[1]),area=sorted(basis(w[:n],"area")[1]))
        else:neg[u]=w
    print(json.dumps(dict(main=h,count=c,any_disagree=x,k_at_close=lengths,example=ex),sort_keys=True,indent=2))
if __name__=="__main__":run()
