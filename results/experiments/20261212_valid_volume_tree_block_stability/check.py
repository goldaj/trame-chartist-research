import json
from hashlib import sha256
from pathlib import Path
import numpy as np
import base

def diagnostic(t,y,pri,Q):
    result=base_summary(t,y,pri,Q)
    assert len(t)==43800 and abs(result["interaction"]-.001486)<.00001
    hit=np.stack([(p>pri)==y for p in Q])
    o=(t-3600).astype("datetime64[s]")
    def calc(m):
        if not ((m&y).any() and (m&~y).any()):return [None,None]
        ba=(hit[:,m&y].mean(1)+hit[:,m&~y].mean(1))/2
        return [float(ba[4]-ba[3]-ba[2]+ba[1]),float(ba[4]-ba[0])]
    u=o.astype("datetime64[Y]")
    yrs=np.unique(u)
    annual={str(q):[int(sum(u==q)),*calc(u==q),*calc(u!=q)] for q in yrs}
    _,inv=np.unique(o.astype("datetime64[M]"),return_inverse=True)
    b=lambda w:np.bincount(inv,weights=w)
    den=np.stack([b(y),b(~y)],axis=1)
    stat=np.stack([np.stack([b(h&y),b(h&~y)],axis=1) for h in hit])
    ix=np.random.default_rng(20261212).integers(len(den),size=(2000,len(den)))
    count=den[ix].sum(1)
    ba=(stat[:,ix,:].sum(2)/count[None,:,:]).mean(-1)
    assert 60<=len(den)<=61
    result.update(years=annual,months=len(den),month_CI=np.quantile([ba[4]-ba[3]-ba[2]+ba[1],ba[4]-ba[0]],[.025,.975],axis=1).T.tolist())
    return result

base_summary=base.summarize
if __name__=="__main__":
    assert sha256(Path(base.__file__).read_bytes()).hexdigest()=="b72a25f95441fa56477bf202d6467ccb2004b1efb904a0f58ae9ab130a04cc44"
    base.summarize=diagnostic
    base.main()
