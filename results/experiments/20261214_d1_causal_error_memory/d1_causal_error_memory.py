from datetime import datetime,timezone
from hashlib import sha256
from pathlib import Path
from collections import defaultdict
import numpy as np,json,sys
def run(p):
    assert sha256(p.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
    with np.load(p,allow_pickle=False) as g:
        t=g['t'];y=g['y'].astype(bool);p0=g['additive'];prior=g['prior']
    assert len(t)==1826 and (t%86400==0).all() and np.all(np.diff(t)>0) and t.max()<1640995200
    q=p0>prior;gap=np.abs(p0-prior)<=.02;err=q!=y
    _,b=np.unique((t+3*86400)//604800,return_inverse=True)
    K=b.max()+1;rng=np.random.default_rng(20261214);ix=rng.integers(K,size=(4096,K))
    w=lambda v:np.bincount(b,weights=v,minlength=K)[ix].sum(axis=1)
    gW=np.where(y,.5/y.sum(),.5/(~y).sum())
    groups=defaultdict(list)
    for i,k in enumerate(t-86400):
        s=datetime.fromtimestamp(int(k),tz=timezone.utc)
        if gap[i]:groups[(s.year,s.month,bool(q[i]))].append(i)
    groups=[np.asarray(z) for z in groups.values()]
    base=float(gW[~err].sum())
    def evaluate(mask):
        v=np.where(mask,np.where(err,1,-1),0)
        return dict(score=float(base+np.dot(v,gW)),changed=int(mask.sum()),repaired=int((mask&err).sum()),harmed=int((mask&~err).sum()),
                    ci95_delta=np.quantile(.5*(w(v*y)/w(y)+w(v*~y)/w(~y)),[.025,.975]).tolist())
    output=dict(TWIN=base,all_low=evaluate(gap),arms={})
    for look in (90,180):
        m=np.zeros(len(t),bool);eligible=0
        for i,k in enumerate(t):
            if not gap[i]:continue
            end=np.searchsorted(t,k-86400,side='left')
            start=np.searchsorted(t,k-(look+1)*86400,side='left')
            if end<=start:continue
            ids=np.arange(start,end);assert (t[ids]<k-86400).all()
            e=ids[gap[ids]&(q[ids]==q[i])]
            if len(e)<20 or len(set(y[ids]))!=2:continue
            eligible+=1
            r=y[ids].mean();weights=np.where(y[e],.5/r,.5/(1-r))
            m[i]=np.dot(np.where(err[e],1,-1),weights)>=.05*weights.sum()
        temp=[]
        for _ in range(100):
            I=np.concatenate([rng.choice(g,int(m[g].sum()),replace=False) for g in groups])
            assert len(I)==m.sum()
            temp.append(float(base+np.dot(np.where(err[I],1,-1),gW[I])))
        output['arms'][str(look)]=dict(eligible=eligible,**evaluate(m),placebo=np.quantile(temp,[.025,.5,.975]).tolist())
    return output
if __name__=='__main__':print(json.dumps(run(Path(sys.argv[1])),indent=2))
