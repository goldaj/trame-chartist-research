"""Matched support diagnosis from D1-1219, no new fit."""
import json,sys,numpy as np
from hashlib import sha256
from pathlib import Path
from research.token_grammar.h1_bivariate_median_d1_1219 import encode,tr,read
def run(path):
    d=np.load(path); t,y,p=(d[k] for k in ("t","y","prior"));y=y.astype(bool);valid=d["valid"]
    f=Path("input");assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    mt,mx=read("H1",f,tr.H1);assert len(t)==1826 and t.max()<tr.END
    want=(t-2*tr.DAY)[:,None]-tr.H1*np.arange(72,-1,-1)
    ix=np.minimum(np.searchsorted(mt,want),len(mt)-1)
    closes=mx[ix,3]; vol=mx[ix[:,1:],4]
    keep=(mt[ix]==want).all(axis=1)&(closes>0).all(axis=1)&np.isfinite(closes).all(axis=1)&(vol>=0).all(axis=1)&np.isfinite(vol).all(axis=1)&(np.where(np.isfinite(vol),vol,0).reshape(-1,3,24).sum(axis=2)>0).all(axis=1)
    assert np.array_equal(keep,valid)
    r=np.diff(np.log(np.where(keep[:,None],closes,1)),axis=1).reshape(-1,12,6).sum(2)
    v=np.where(keep[:,None],vol,0).reshape(-1,12,6).sum(2)
    a={k:encode(r,v,k) for k in ("true","price","rotate")}
    ds=np.rint(a["true"][:,1]*12).astype(int);assert int((ds>0).sum())==601
    b=d["base"]>p; out={}
    for k,j in (("true","cross"),("price","price_long"),("rotate","rotate_long")):
        z=np.rint(a[k][:,1]*12).astype(int); c=d[j]>p
        diff=(c==y).astype(int)-(b==y).astype(int)
        w=np.where(y,.5/y.sum(),.5/(~y).sum())
        table={}
        for i in (0,5,7,9,11):
            sel=z==i
            table[i]=dict(n=int(sel.sum()),correct=int((diff[sel]==1).sum()),incorrect=int((diff[sel]==-1).sum()),
                contribution_pp=float(100*(w[sel]*diff[sel]).sum()))
        out[k]=dict(table=table,closed_overlap=int(((z>0)&(ds>0)).sum()),
            equal_timed_sign=int(((z>0)&(z==ds)&(a[k][:,2]==a["true"][:,2])).sum()))
    assert sum(v["correct"]+v["incorrect"] for v in out["true"]["table"].values())==193
    return dict(n=len(t),source=tr.SOURCE,results=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1]),sort_keys=True,indent=2))
