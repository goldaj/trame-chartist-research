"""Sensitivity of the emitted token to state restoration versus cold restart."""
from pathlib import Path
from hashlib import sha256
import json
import numpy as np
from research.token_grammar.formstop_h1_947 import parse,build,tr,read

W=(12,24,48,96,192)
def main():
    tab=build()
    h=np.arange(1024)*tr.H1; z=np.zeros(1024,int)
    a=parse(h,z,"full",tab);b=parse(h[1:],z[1:],"full",tab)
    assert ((a[3:,2]!=b[2:,2])).all()
    f=Path("input");assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    ts,raw=read("H1",f,tr.H1)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    offset=np.searchsorted(ts,stamp("2013-01-01")-27*tr.H1)
    ts=ts[offset:];raw=raw[offset:]
    good=np.isfinite(raw).all(1)&(raw[:,0]>0)
    ratio=np.divide(raw[:,3],raw[:,0],out=np.ones(len(raw)),where=raw[:,0]>0)
    r=np.where(ratio<.9988,0,np.where(ratio>1.0012,2,1));r[~good]=-1
    v=parse(ts,r,"full",tab)
    at=np.arange(stamp("2017-01-01"),stamp("2022-01-01"),47*tr.H1)-3*tr.H1
    idx=np.minimum(np.searchsorted(ts,at),len(ts)-1)
    idx=np.array([i for i,t in zip(idx,at,strict=True) if ts[i]==t and i>=191 and
                  ts[i]-ts[i-191]==191*tr.H1 and good[i-191:i+1].all() and v[i,0]>0])
    out={}
    for l in W:
        b=np.array([parse(ts[i-l+1:i+1],r[i-l+1:i+1],"full",tab)[-1] for i in idx])
        a=v[idx]; d=a!=b
        out[l]=dict(any_disagreement=int(d.any(1).sum()),age_disagreement=int(d[:,2].sum()),
                    duration_disagreement=int(d[:,1].sum()),kind_disagreement=int(d[:,3].sum()))
    print(json.dumps(dict(n_markers=len(at),common_markers=len(idx),results=out,
                          source_sha256=tr.SOURCE,labels_loaded=False),indent=2))


if __name__=="__main__":
    main()
