import sys,json,hashlib
from pathlib import Path
from datetime import datetime,timezone
import numpy as np
B=lambda y:int(datetime(y,1,1,tzinfo=timezone.utc).timestamp())
def features(t,e,h,k=48):
    cut=t-2*h; ind=np.searchsorted(t,cut)
    raw=ind[:,None]-np.arange(k-1,-1,-1);j=raw.clip(0,len(t)-1)
    use=(raw>=0).all(axis=1)&(ind<len(t))
    use &=(t[j]==cut[:,None]-np.arange(k-1,-1,-1)*h).all(axis=1)
    v=e[j];pos=v==1;neg=v==-1;u=np.arange(k)
    use &=pos.any(axis=1)&neg.any(axis=1)
    p=np.where(pos,u,-1).max(axis=1);m=np.where(neg,u,-1).max(axis=1)
    a=k-1-np.maximum(p,m)
    out=np.array([np.abs(p-m)/(k-1),a]).T;out[~use,:]=0
    assert np.all(out[:,0]>=0) and np.all(out[:,0]<=1) and np.all(a[use]<=46)
    return out,use
def one(ref,h,key,sha):
    assert hashlib.sha256(Path(ref).read_bytes()).hexdigest()==sha
    with np.load(ref,allow_pickle=False) as g:t,y,prior,p=(g[z] for z in ("t","y","prior",key))
    assert t[-1]<B(2022) and (np.diff(t)>0).all() and (t%h==0).all()
    y=y.astype(bool);base=p>prior
    f,use=features(t,y.astype(int)-base.astype(int),h)
    for i in [51,100,len(t)//2,len(t)-3,len(t)-1]:
        z=y.copy();z[t>t[i]-2*h]=~z[t>t[i]-2*h]
        F,U=features(t,z.astype(int)-base.astype(int),h)
        assert np.array_equal(f[:i+1],F[:i+1]) and np.array_equal(use[:i+1],U[:i+1])
    M=t>=B(2021);assert M.sum()==(8760 if h==3600 else 365)
    y,base,prior,p,f,use=(x[M] for x in (y,base,prior,p,f,use))
    v=.02*f[:,0];w=v*(1-f[:,1]/47)
    baseline=(base[y].mean()+(~base[~y]).mean())/2
    ex=(np.where(base,p-v<=prior,p+v>prior)&use)
    at=(np.where(base,p-w<=prior,p+w>prior)&use)
    assert np.all(at<=ex)
    def stat(x):
        up=int((x&y&~base).sum());dn=int((x&~y&base).sum())
        return dict(possible=int(x.sum()),up_err=up,down_err=dn,ceiling=baseline+.5*(up/y.sum()+dn/(~y).sum()))
    return dict(n=len(t[M]),baseline=baseline,raw=stat(ex),freshness=stat(at),eligible=int(use.sum()),age_max=float(f[use,1].max()),age_mean=float(f[use,1].mean()))
def main(h,d):
    print(json.dumps(dict(H1=one(h,3600,"cut","ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"),D1=one(d,86400,"additive","2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383")),indent=2))
if __name__=="__main__":main(*sys.argv[1:])
