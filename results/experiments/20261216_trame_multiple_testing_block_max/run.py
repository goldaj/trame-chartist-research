#!/usr/bin/env python3
"""Block-max audit of a frozen menu; no training or 2022+ files."""
from pathlib import Path
import argparse,hashlib,json
import numpy as np
REF={
 "H1":("exotic115/private_predictions.npz","a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01","cut"),
 "J1":("daily39/private_predictions.npz","2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383","additive")}
def audit(root,nm):
    file,sha,base=REF[nm];p=root/file
    assert hashlib.sha256(p.read_bytes()).hexdigest()==sha
    with np.load(p,allow_pickle=False) as d:
        T=d["t"]; assert T.max()<1640995200 and np.all(np.diff(T)>0)
        y=d["y"].astype(bool);cut=d[base]>d["prior"]
        keys=[k for k in d.files if k not in ("t","y","prior",base)]
        assert len(keys)==8
        pred=np.stack([d[k]>d["prior"] for k in keys],axis=1)
    w=np.where(y,.5/y.sum(),.5/(~y).sum())
    U=((pred==y[:,None]).astype(int)-(cut==y)[:,None].astype(int))*w[:,None]
    effect=U.sum(0)
    out={"n":len(T),"base_ba":float(w@(cut==y)),"candidate_ba":dict(zip(keys,(w@(pred==y[:,None])).tolist()))}
    for l in (7,14):
        _,blocks=np.unique((T-4*86400)//(l*86400),return_inverse=True)
        M=np.zeros((blocks.max()+1,len(keys)))
        np.add.at(M,blocks,U)
        M-=M.mean(0)
        scale=np.sqrt(np.sum(M*M,axis=0))
        ok=scale>1e-14
        assert ok.any()
        N=(np.random.default_rng(1216).integers(0,2,(10000,len(M)),dtype=np.int8).astype(float)*2-1)@M[:,ok]
        Z=N/scale[ok]; mx=Z.max(1); kcrit=np.quantile(mx,.95)
        B=np.flatnonzero(ok)
        z=effect[ok]/scale[ok];vals={}
        for j,i in enumerate(B):
            vals[keys[i]]={"delta":float(effect[i]),
              "p_single":float((1+(Z[:,j]>=z[j]).sum())/10001),
              "p_family":float((1+(mx>=z[j]).sum())/10001),
              "simultaneous_lower95":float(effect[i]-kcrit*scale[i]),
              "gain_for_simultaneous_separation":float(kcrit*scale[i])}
        out[str(l)]={"blocks":len(M),"critical_max":float(kcrit),"by_candidate":vals,
                     "zero_variance":[k for k,b in zip(keys,ok,strict=True) if not b],
                     "largest_observed_delta":float(max(effect))}
    return out
if __name__=="__main__":
    a=argparse.ArgumentParser()
    a.add_argument("root",type=Path)
    p=a.parse_args()
    print(json.dumps({k:audit(p.root,k) for k in REF},indent=2,allow_nan=False))
