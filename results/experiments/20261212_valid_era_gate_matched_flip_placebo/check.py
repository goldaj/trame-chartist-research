import json
from hashlib import sha256
from pathlib import Path
import numpy as np
import base

def diagnostic(t,y,pri,Q):
    result=summary(t,y,pri,Q)
    assert result["changes"]==[2,9] and abs(result["scores"]["era_gate"][0]-.5410537862524121)<1e-12
    origin=(t-86400).astype("datetime64[s]").astype("datetime64[M]")
    sign=Q[0]>pri
    flip=sign!=(Q[2]>pri)
    hit=sign==y
    w=np.where(y,.5/sum(y),.5/sum(~y))
    values=np.where(hit,-w,w)
    rng=np.random.default_rng(20261212);dist=np.zeros(2000);fixed=0;cells=0;expfix=0.
    for m in np.unique(origin):
        for d in (False,True):
            idx=np.flatnonzero((origin==m)&(sign==d))
            idx=idx[np.argsort(abs(Q[0][idx]-pri[idx]),kind="stable")]
            for group in np.array_split(idx,3):
                n=int(sum(flip[group]))
                if not n:continue
                cells+=1;fixed+=n if n==len(group) else 0
                expfix+=n*float(np.mean(~hit[group]))
                draws=np.stack([rng.choice(group,n,replace=False) for _ in dist])
                assert (np.diff(np.sort(draws,axis=1),axis=1)>0).all()
                dist+=values[draws].sum(1)
    actual=float(sum(values[flip]))
    assert abs(actual-(result["scores"]["era_gate"][0]-result["scores"]["TWIN"][0]))<1e-12
    result.update(placebo=dict(strata_with_flips=cells,fixed_flips=fixed,expected_repairs=expfix,
      actual_delta=actual,tail=float(np.mean(dist>=actual-1e-12)),q=np.quantile(dist,[.025,.5,.975]).tolist()))
    return result
summary=base.score
if __name__=="__main__":
    assert sha256(Path(base.__file__).read_bytes()).hexdigest()=="ddd5c62895d28570499b94c16dab4b6d3c177e742342482e3f827297ba9021c0"
    base.score=diagnostic
    base.main()
