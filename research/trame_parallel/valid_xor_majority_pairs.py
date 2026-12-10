"""Direction disagreement under a one-step phase rotation, frozen forecasts only."""
import json
from pathlib import Path
from hashlib import sha256
import numpy as np
PINS={"H1":("xorphase_h1_1047","b118a07e0937906d75cf9039a0e7f6e77c624854300fddd036144c947fe56ce7",43800),
      "D1":("xorphase_d1_947","03cf67fc82efb20f7008e5da52694348819ec4ac45598abeba01adc3fdb78af7",1826)}
out={}
for hz,(p,h,n) in PINS.items():
    f=Path("experiments-local",p,"a","private_predictions.npz");assert sha256(f.read_bytes()).hexdigest()==h
    with np.load(f,allow_pickle=False) as z:
        t=z["t"].astype("datetime64[s]");assert len(t)==n and (t[1:]>t[:-1]).all() and t.max()<np.datetime64("2022-01-01")
        y,prior=z["y"],z["prior"];v=np.where(y,.5/y.sum(),.5/(~y).sum())
        pairs=[("cross","anyphase_long"),("cross","original_long"),("cross","matched_long"),("cross","base")]
        a={}
        for u,w in pairs:
            q,r=z[u]>prior,z[w]>prior
            b=(q==y).astype(int)-(r==y).astype(int)
            a[u+"-"+w]=dict(flips=int((q!=r).sum()),balanced_delta=float(v@b),gain=int((b>0).sum()),harm=int((b<0).sum()))
        out[hz]=a
print(json.dumps(out,indent=2,sort_keys=True))
