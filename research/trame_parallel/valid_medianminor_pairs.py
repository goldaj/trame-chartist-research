"""Frozen ablation of the paired opposite local median controls, paired decisions."""
import json
from pathlib import Path
from hashlib import sha256
import numpy as np
PINS={"H1":("medianminor_h1_1057","2a1f2ee1ec29d19f007607591fc23d48f852e90811a66ef91aa25b745628b5e9",43800),
      "D1":("medianminor_d1_957","1173602590beee9d8310c921cac40a0455c7c35b55909b1aa23f41441b14952d",1826)}
out={}
for hz,(p,h,n) in PINS.items():
    f=Path("experiments-local",p,"a","private_predictions.npz");assert sha256(f.read_bytes()).hexdigest()==h
    with np.load(f,allow_pickle=False) as z:
        t=z["t"].astype("datetime64[s]");assert len(t)==n and (t[1:]>t[:-1]).all() and t.max()<np.datetime64("2022-01-01")
        y,prior=z["y"],z["prior"];v=np.where(y,.5/y.sum(),.5/(~y).sum())
        pairs=[("cross","majority_long"),("cross","nonagree_long"),("cross","matched_long"),("cross","duration_long"),("cross","histogram_long"),("cross","base")]
        a={}
        for u,w in pairs:
            q,r=z[u]>prior,z[w]>prior
            b=(q==y).astype(int)-(r==y).astype(int)
            a[u+"-"+w]=dict(flips=int((q!=r).sum()),balanced_delta=float(v@b),gain=int((b>0).sum()),harm=int((b<0).sum()))
        out[hz]=a
print(json.dumps(out,indent=2,sort_keys=True))
