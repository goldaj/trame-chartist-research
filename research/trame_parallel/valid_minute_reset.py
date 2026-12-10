"""Audit whether minute-cancellation frontiers bridge explicitly zero-volume bars."""
import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
W=24
def front(w,reset):
    n=len(w);i=np.arange(n);depth=np.zeros(n,int); stack=np.zeros_like(w);out=depth.copy();peak=depth.copy()
    for k,j in enumerate(w.T,1):
        gap=reset[:,k-1]
        depth[gap]=0;peak[gap]=0
        m=j!=0
        inv=m&(depth>0)&(stack[i,np.maximum(depth-1,0)]==-j)
        push=m&~inv
        stack[i[push],depth[push]]=j[push]
        depth+=push.astype(int)-inv.astype(int)
        peak=np.maximum(peak,depth)
        out[(out==0)&m&(depth==0)&(peak>=2)]=k
    return out

def audit():
    root=Path(".");f=root/"input"
    pins=tr.validate_minute_sources(f,root/"input-manifest.json")
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,_=tr.hourly(root,54);t=dt["t"]
    mt,mx=read("M1",f,60);grid=t[:,None]-3*tr.H1-60*np.arange(W,-1,-1)
    j=np.minimum(np.searchsorted(mt,grid),len(mt)-1)
    o=mx[j[:,1:],0];c=mx[j[:,1:],3];v=mx[j,4]
    assert len(t)==43800 and (mt[j]==grid).all() and grid.max()<tr.END
    assert np.isfinite(np.c_[o,c,v]).all() and (v>=0).all() and (o>0).all() and (c>0).all()
    q=np.sign(np.diff(v,axis=1));x=np.sign(c-o)*np.where(q>0,1,2)
    x[(q==0)|(v[:,1:]==0)|(v[:,:-1]==0)]=0
    z=v[:,1:]==0
    a=front(x,np.zeros_like(z));b=front(x,z)
    assert (a>0).sum()==3730
    assert (a[~z.any(axis=1)]==b[~z.any(axis=1)]).all()
    yr=t.astype("datetime64[s]").astype("datetime64[Y]").astype(str)
    out={}
    for year in ["all",*np.unique(yr)]:
        m=np.ones(len(t),bool) if year=="all" else yr==year
        close=(a>0)&m; both=(a>0)&(b>0)&m
        before=np.arange(1,W+1)[None,:]<a[:,None]
        out[year]=dict(total=int(m.sum()),zero_windows=int((z.any(1)&m).sum()),closed=int(close.sum()),
            closed_with_zero_prefix=int((close&(before&z).any(1)).sum()),
            lost=int((close&(b==0)).sum()),new=int(((a==0)&(b>0)&m).sum()),
            earlier=int((both&(b<a)).sum()),later=int((both&(b>a)).sum()))
    return dict(years=out,pins=pins)
if __name__=="__main__":print(json.dumps(audit(),sort_keys=True,indent=2))
