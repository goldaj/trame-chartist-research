import hashlib
import json
from pathlib import Path
import numpy as np

def masks(t,p,y):
    idx=[np.searchsorted(t,t-h*3600) for h in (2,3,4)]
    same=np.logical_and.reduce([(t[i]==t-h*3600)&(p[i]==p) for i,h in zip(idx,(2,3,4))])
    return same, same & np.logical_and.reduce([p[i]!=y[i] for i in idx])

def run(f):
    b=Path(f).read_bytes()
    assert hashlib.sha256(b).hexdigest()=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
    with np.load(f) as z:
        end=z['t'].astype('int64');p=z['cut']>z['prior'];y=z['y'].astype(bool)
    assert len(end)==43800 and np.all(np.diff(end)>0) and end[-1]<1640995200
    t=end-3600
    tf=np.arange(8)*3600;pf=np.ones(8,dtype=bool);yf=pf.copy();yf[:4]=False
    assert np.flatnonzero(masks(tf,pf,yf)[1]).tolist()==[4,5]
    assert not masks(tf[1:],pf[1:],yf[1:])[1][3]
    same,hit=masks(t,p,y)
    wrong=p!=y;n=np.bincount(y.astype(int));w=.5/n[y.astype(int)]
    base=float(w[~wrong].sum())
    impact=np.where(wrong,w,-w)
    def score(m):
        return dict(n=int(m.sum()),repairs=int((m&wrong).sum()),harms=int((m&~wrong).sum()),
                    score=base+float(impact[m].sum()),perfect=base+float(w[m&wrong].sum()))
    years=t.astype('datetime64[s]').astype('datetime64[Y]')
    rng=np.random.default_rng(20261214)
    groups=[]
    for year in np.unique(years):
        for q in (False,True):
            m=(years==year)&(p==q)
            groups.append((impact[m&same],int((m&hit).sum())))
    null=[sum(rng.choice(arr,k,replace=False).sum() for arr,k in groups if k) for _ in range(256)]
    # Non-overlapping UTC weeks. Recompute class normalization in the resample.
    g=(t+3*86400)//604800;idx=g-g.min()
    sums=np.stack([np.bincount(idx,weights=(y==s),minlength=idx.max()+1) for s in (False,True)])
    ds=np.stack([np.bincount(idx,weights=(y==s)*hit*np.where(wrong,1.,-1.),minlength=idx.max()+1) for s in (False,True)])
    take=rng.integers(0,sums.shape[1],size=(1024,sums.shape[1]))
    boot=.5*(ds[:,take].sum(axis=-1)/sums[:,take].sum(axis=-1)).sum(axis=0)
    return dict(n=len(t),cut=base,actual=score(hit),persistent=score(same),
               permutation_delta_quantiles=np.quantile(null,[.025,.5,.975]).tolist(),block_delta_ci=np.quantile(boot,[.025,.975]).tolist())
if __name__=='__main__':
    import sys
    print(json.dumps(run(sys.argv[1]),indent=2))
