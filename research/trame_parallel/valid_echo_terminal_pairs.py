"""Frozen ablation of the matched echo terminal feature comparisons, paired decisions."""
import json
from pathlib import Path
from hashlib import sha256
import numpy as np
PINS={"H1":("echoterm_h1_1062","a11858f2d2dd7a1a61cb2727b900b0ff26e2b8a95179650533a6562f8f2eda6c",43800),
      "D1":("echoterm_d1_962","c19ac30d8df4085e420f30013a2e7874f88e57603268c89949fb1dca200476f6",1826)}
out={}
for hz,(p,h,n) in PINS.items():
    f=Path("experiments-local",p,"a","private_predictions.npz");assert sha256(f.read_bytes()).hexdigest()==h
    with np.load(f,allow_pickle=False) as z:
        t=z["t"].astype("datetime64[s]");assert len(t)==n and (t[1:]>t[:-1]).all() and t.max()<np.datetime64("2022-01-01")
        y,prior=z["y"],z["prior"];v=np.where(y,.5/y.sum(),.5/(~y).sum())
        pairs=[("cross","original_long"),("cross","signed_long"),("cross","duration_long"),("cross","histogram_long"),("cross","base")]
        a={}
        for u,w in pairs:
            q,r=z[u]>prior,z[w]>prior
            b=(q==y).astype(int)-(r==y).astype(int)
            a[u+"-"+w]=dict(flips=int((q!=r).sum()),balanced_delta=float(v@b),gain=int((b>0).sum()),harm=int((b<0).sum()))
        out[hz]=a
print(json.dumps(out,indent=2,sort_keys=True))
