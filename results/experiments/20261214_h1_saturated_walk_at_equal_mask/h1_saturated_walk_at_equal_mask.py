from valid_saturated_walk_market import branch,load
from pathlib import Path
import numpy as np
import hashlib,json,sys

def run(f,h):
    t,P=load(Path(f),2021)
    o=(t+1)*3600
    assert len(o)==8759 and o.max()<1640995200
    sha=hashlib.sha256(Path(h).read_bytes()).hexdigest()
    assert sha=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
    with np.load(h) as C:
        origins=C['t'].astype('int64')-3600
        ix=np.searchsorted(origins,o)
        good=ix<len(origins)
        ix=ix[good];P=P[good];o=o[good]
        assert np.array_equal(origins[ix],o)
        y=C['y'][ix].astype(bool)
        p=C['cut'][ix]>C['prior'][ix]
    F,_,X,_=branch(np.sign(np.diff(P[:,:55],prepend=0,axis=1)).astype(int),4)
    G,_,Y,_=branch(np.sign(np.diff(P[:,4:55:5],prepend=0,axis=1)).astype(int),4)
    mask=(F>0)&(G>0)&((X-2)*(Y-2)<0)
    w=.5/np.bincount(y.astype(int))[y.astype(int)]
    wrong=p!=y;base=w[~wrong].sum()
    weighted=np.where(wrong,w,-w)
    day=(o//86400)-(o[0]//86400)
    s=np.stack([np.bincount(day,weights=(y==j)) for j in (False,True)])
    rng=np.random.default_rng(20261214)
    take=rng.integers(s.shape[1],size=(1024,s.shape[1]))
    def score(signal):
        vote=np.where(mask&(signal!=0),signal>0,p)
        changed=vote!=p
        g=np.stack([np.bincount(day,weights=(y==j)*changed*np.where(wrong,1.,-1.)) for j in (False,True)])
        boot=.5*(g[:,take].sum(axis=-1)/s[:,take].sum(axis=-1)).sum(axis=0)
        return dict(n=int(changed.sum()),repairs=int((changed&wrong).sum()),harms=int((changed&~wrong).sum()),
                    score=float(base+weighted[changed].sum()),delta_ci=np.quantile(boot,[.025,.975]).tolist())
    return dict(n=len(o),cut=float(base),mask=int(mask.sum()),perfect=float(base+w[mask&wrong].sum()),
                m1=score(X-2),m5=score(Y-2),last=score(np.sign(P[:,54]-P[:,53])),net=score(np.sign(P[:,54])))
if __name__=='__main__':print(json.dumps(run(*sys.argv[1:]),indent=2))
