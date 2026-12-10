"""Frozen ablation of the paired single exception to opposite local medians, paired decisions."""
import json
from pathlib import Path
from hashlib import sha256
import numpy as np
PINS={"H1":("medianexcept_h1_1058_v2","00d74d1fede909ca3a96a336457f489b5f14da2e9a054801173d6b7c5ef0d5ef",43800),
      "D1":("medianexcept_d1_958","4c91b72b371ad2d9dd171c4ad8edbcecd4a4b558e0d253a1ff2eef8353910e43",1826)}
out={}
for hz,(p,h,n) in PINS.items():
    f=Path("experiments-local",p,"a","private_predictions.npz");assert sha256(f.read_bytes()).hexdigest()==h
    with np.load(f,allow_pickle=False) as z:
        t=z["t"].astype("datetime64[s]");assert len(t)==n and (t[1:]>t[:-1]).all() and t.max()<np.datetime64("2022-01-01")
        y,prior=z["y"],z["prior"];v=np.where(y,.5/y.sum(),.5/(~y).sum())
        pairs=[("cross","strict_long"),("cross","majority_long"),("cross","nonagree_long"),("cross","matched_long"),("cross","duration_long"),("cross","histogram_long"),("cross","base")]
        a={}
        for u,w in pairs:
            q,r=z[u]>prior,z[w]>prior
            b=(q==y).astype(int)-(r==y).astype(int)
            a[u+"-"+w]=dict(flips=int((q!=r).sum()),balanced_delta=float(v@b),gain=int((b>0).sum()),harm=int((b<0).sum()))
        out[hz]=a
print(json.dumps(out,indent=2,sort_keys=True))
