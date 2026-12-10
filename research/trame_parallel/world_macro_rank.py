"""Event ranking from already frozen macro state probabilities."""
from pathlib import Path
from hashlib import sha256
import json
import sys
import numpy as np
from research.trame_parallel.world_failure_budget import PINS


def score(y,p):
    k=int(y.sum())
    assert k>0 and np.isfinite(p).all() and (p>=0).all() and (p<=1).all()
    order=np.argsort(-p,kind='stable')
    truth=y[order]; s=p[order]
    edges=np.r_[0,np.flatnonzero(s[1:]!=s[:-1])+1,len(s)]
    counts=np.add.reduceat(truth.astype(int),edges[:-1])
    ap=float((counts*np.cumsum(counts)/edges[1:]).sum()/k)
    band=np.searchsorted(edges[1:],k)
    before=int(counts[:band].sum())
    slots=k-int(edges[band]); sizes=int(edges[band+1]-edges[band]); inside=int(counts[band])
    ranks=np.array([[int((p>v).sum())+1,int((p>=v).sum())] for v in p[y]])
    bounds=[before+max(0,inside-(sizes-slots)),before+min(slots,inside)]
    return dict(ap=ap,event_count=k,brier=float(np.mean((p-y)**2)),
                top_k_true_bounds=bounds,median_tied_rank_bounds=np.median(ranks,axis=0).tolist(),
                maximum_probability=float(p.max()),mean_event_probability=float(p[y].mean()))


def main(paths):
    y=np.array([True,False,True,False])
    assert score(y,np.ones(4)*.5)['ap']==.5
    assert score(y,y.astype(float))['top_k_true_bounds']==[2,2]
    out={}
    for (h,n,count,pin),p in zip(PINS,paths,strict=True):
        assert sha256(p.read_bytes()).hexdigest()==pin
        with np.load(p,allow_pickle=False) as d:
            t=d['t'].astype('datetime64[s]')
            assert len(t)==n and (t[1:]>t[:-1]).all() and t.max()<np.datetime64('2022-01-01')
            out[h]={}
            for series in ('M2','CPI'):
                y=d[series+'_mask']==2
                out[h][series]={'base_rate':float(y.mean()),'n':n,**{
                    m:score(y,d[series+'_'+m+'_mask'][:,2]) for m in ('calendar','conditional')}}
            out[h]['archive_sha256']=pin
    print(json.dumps(out,indent=2))


if __name__=='__main__':
    main(list(map(Path,sys.argv[1:])))
