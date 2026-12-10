"""Frozen ablation of the neighbor context for identified insertion, paired decisions."""
import json
from pathlib import Path
from hashlib import sha256
import numpy as np
PINS={"H1":("insnear_h1_1069","3d62f3cd877383a5c01f589e5789e262e2de4f13bfa9cd7544389cb33a8b2358",43800),
      "D1":("insnear_d1_969","89c45b56e1638e956064f1ee188d66fc719c436608e509a639e115c968e7594d",1826)}
out={}
for hz,(p,h,n) in PINS.items():
    f=Path("experiments-local",p,"a","private_predictions.npz");assert sha256(f.read_bytes()).hexdigest()==h
    with np.load(f,allow_pickle=False) as z:
        t=z["t"].astype("datetime64[s]");assert len(t)==n and (t[1:]>t[:-1]).all() and t.max()<np.datetime64("2022-01-01")
        y,prior=z["y"],z["prior"];v=np.where(y,.5/y.sum(),.5/(~y).sum())
        pairs=[("cross","same_sparse_long"),("cross","original_long"),("cross","duration_long"),("cross","third_sparse_long"),("cross","histogram_long"),("cross","base")]
        a={}
        for u,w in pairs:
            q,r=z[u]>prior,z[w]>prior
            b=(q==y).astype(int)-(r==y).astype(int)
            a[u+"-"+w]=dict(flips=int((q!=r).sum()),balanced_delta=float(v@b),gain=int((b>0).sum()),harm=int((b<0).sum()))
        out[hz]=a
print(json.dumps(out,indent=2,sort_keys=True))
