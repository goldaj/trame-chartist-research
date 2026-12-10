"""Measure reachable error correction solely on centered-return closures."""
import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
from research.trame_parallel.world_centered_quote import cuts

def audit():
    root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    ht,h=read("H1",f,tr.H1)
    result={}
    for name,record,step,lag,key in [
        ("H1",tr.hourly(root,54)[0],tr.H1,3,"cut"),
        ("D1",tr.daily_record(root,38)[0],tr.DAY,2,"additive")]:
        t,y,p,q=[record[k] for k in ("t","y","prior",key)]
        grid=t[:,None]-lag*step-tr.H1*np.arange(12,-1,-1)
        assert grid.max()<tr.END and len(t)==(43800 if name=="H1" else 1826)
        j=np.minimum(np.searchsorted(ht,grid),len(ht)-1)
        close=h[j,3]
        ok=(ht[j]==grid).all(axis=1)&(close>0).all(axis=1)&np.isfinite(close).all(axis=1)
        ret=np.diff(np.log(close[ok]),axis=1)
        x=np.where(np.abs(ret)>.001,np.sign(ret),0).astype(int)
        ordinary,center=cuts(x)
        nactive=(x!=0).cumsum(axis=1)[np.arange(len(x)),np.maximum(center-1,0)]
        masks={"ordinary":ordinary>0,"center":center>0,"beyond_four":(center>0)&(nactive>4),"strict_delay":center>ordinary}
        base=(q>p)==y
        val=lambda a:float(.5*sum(a[y==i].mean() for i in (0,1)))
        d={}
        for label,z in masks.items():
            cut=np.zeros(len(t),bool);cut[ok]=z
            d[label]=dict(n=int(cut.sum()),eligible_errors=int((cut&~base).sum()),oracle=val(base|cut))
        result[name]=dict(n=len(t),complete=int(ok.sum()),base=val(base),masks=d)
    return result

if __name__=="__main__":print(json.dumps(audit(),sort_keys=True,indent=2))
