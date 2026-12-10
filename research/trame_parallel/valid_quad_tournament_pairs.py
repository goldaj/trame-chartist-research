"""Frozen ablation of the quadratic versus linear tournament, paired decisions."""
import json
from pathlib import Path
from hashlib import sha256
import numpy as np
PINS={"H1":("tournq_h1_1064","d526c6bc77e92eab381b121d984443036b8df249add9eefd4232cc148b102203",43800),
      "D1":("tournq_d1_964","b4e7900c30cd788e895b549cf7b53dc8fc8dc2b5e37a8d101e88d6cfdff22d55",1826)}
out={}
for hz,(p,h,n) in PINS.items():
    f=Path("experiments-local",p,"a","private_predictions.npz");assert sha256(f.read_bytes()).hexdigest()==h
    with np.load(f,allow_pickle=False) as z:
        t=z["t"].astype("datetime64[s]");assert len(t)==n and (t[1:]>t[:-1]).all() and t.max()<np.datetime64("2022-01-01")
        y,prior=z["y"],z["prior"];v=np.where(y,.5/y.sum(),.5/(~y).sum())
        pairs=[("cross","linear_long"),("cross","older_weight_long"),("cross","matched_long"),("cross","duration_long"),("cross","histogram_long"),("cross","base")]
        a={}
        for u,w in pairs:
            q,r=z[u]>prior,z[w]>prior
            b=(q==y).astype(int)-(r==y).astype(int)
            a[u+"-"+w]=dict(flips=int((q!=r).sum()),balanced_delta=float(v@b),gain=int((b>0).sum()),harm=int((b<0).sum()))
        out[hz]=a
print(json.dumps(out,indent=2,sort_keys=True))
