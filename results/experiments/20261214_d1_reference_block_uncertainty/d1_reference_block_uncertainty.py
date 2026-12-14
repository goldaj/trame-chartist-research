from pathlib import Path
import numpy as np
import hashlib,json
def run():
    f=Path('daily39/private_predictions.npz')
    assert hashlib.sha256(f.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
    with np.load(f) as d:
        o=d['t'].astype('int64')-86400;p=d['additive']>d['prior'];y=d['y'].astype(bool)
    assert len(o)==1826 and (o%86400==0).all() and (np.diff(o)==86400).all() and o.max()<1640995200
    N=np.bincount(y.astype(int));c=p==y
    R=np.array([c[~y].mean(),c[y].mean()]);rng=np.random.default_rng(20261214)
    iid=.5*(rng.binomial(N[0],R[0],4096)/N[0]+rng.binomial(N[1],R[1],4096)/N[1])
    def stat(x):
        return dict(n=len(x),sd=float(np.std(x,ddof=1)),q=np.quantile(x,[.025,.05,.5,.95,.975]).tolist())
    out=dict(n=len(o),by_class=N.tolist(),twin=float(R.mean()),iid=stat(iid))
    for k,g in [('weekly',(o//86400+3)//7),('monthly',o.astype('datetime64[s]').astype('datetime64[M]'))]:
        U,idx=np.unique(g,return_inverse=True)
        M=np.stack([np.bincount(idx,weights=y==s) for s in (False,True)])
        C=np.stack([np.bincount(idx,weights=(y==s)&c) for s in (False,True)])
        t=rng.integers(len(U),size=(4096,len(U)))
        denominators=M[:,t].sum(axis=-1)
        assert np.all(denominators>0)
        x=.5*(C[:,t].sum(axis=-1)/denominators).sum(axis=0)
        out[k]=dict(blocks=len(U),**stat(x))
    return out
if __name__=='__main__':print(json.dumps(run(),indent=2))
