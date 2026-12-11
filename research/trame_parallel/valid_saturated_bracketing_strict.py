"""Find strict hidden reversals with truncated sums; compare frozen H1 arms."""
from pathlib import Path
import numpy as np,json,sys
from research.token_grammar.saturated_bracketing_neutral_h1_1167 import T
def masks(w):
    n=w.shape[1];m={}
    for k in range(1,n+1):
        for i in range(n-k+1):
            j=i+k
            if k==1:m[i,j]=1<<(w[:,i]+2)
            else:
                q=np.zeros(len(w),int)
                for s in range(i+1,j):q|=T[m[i,s],m[s,j]]
                m[i,j]=q
    l=w[:,0].copy();r=w[:,-1].copy()
    for i in range(1,n):l=np.clip(l+w[:,i],-2,2);r=np.clip(r+w[:,n-1-i],-2,2)
    return l,r,m[0,n]
def audit(n):
    count=0;z=0;first=None
    for start in range(0,5**n,16384):
        w=(np.arange(start,min(start+16384,5**n))[:,None]//(5**np.arange(n)))%5-2
        l,r,m=masks(w)
        s=((l>0)&(r>0)&((m&3)!=0))|((l<0)&(r<0)&((m&24)!=0))
        count+=int(s.sum());z+=int(((l*r>0)&((m&4)!=0)).sum())
        if first is None and s.any():
            i=np.flatnonzero(s)[0];first=dict(w=w[i].tolist(),left=int(l[i]),right=int(r[i]),possible=[v for v in range(-2,3) if m[i]&(1<<(v+2))])
    return dict(n=5**n,strict=count,neutral=z,first=first)
def market(part):
    with np.load(Path("experiments-local/saturated_bracketing_neutral_h1_1167")/part/"private_predictions.npz",allow_pickle=False) as x:
        t,y,prior=x["t"],x["y"],x["prior"]
        assert len(t)==43800 and np.all(t<1640995200)
        def pair(candidate,control):
            a=x[candidate]>prior;b=x[control]>prior
            f=a!=b
            month=t.astype('datetime64[s]').astype('datetime64[M]').astype(int)
            month-=month.min()
            draw=np.random.default_rng(1167).multinomial(60,np.full(60,1/60),size=20000)
            pos=np.bincount(month,weights=y);neg=np.bincount(month,weights=~y)
            g=(a==y).astype(int)-(b==y).astype(int)
            s=.5*((draw@np.bincount(month,weights=g*y))/(draw@pos)+(draw@np.bincount(month,weights=g*~y))/(draw@neg))
            return dict(repair=int((f&(a==y)).sum()),errors=int((f&(a!=y)).sum()),ci95=np.quantile(s,[.025,.975]).tolist(),lower29=float(np.quantile(s,.05/29)))
        return {b:pair("eligible_long",b) for b in ("base","cross","histogram_long")}
print(json.dumps(dict(fixture={n:audit(n) for n in (6,7,8)},H1=market(sys.argv[1])),indent=2,sort_keys=True))
