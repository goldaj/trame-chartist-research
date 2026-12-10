"""Test whether residual transport geometry changes frozen forecasts."""
import json
from pathlib import Path
from hashlib import sha256
import numpy as np
PINS={"H1":("transport_h1_1048","52b500fbe9d892a1b02f4cd6ccdc7186dbfc3f62f254ad32b4d7b2e6fafa89bd",43800),
      "D1":("transport_d1_948","86efae4430c7cdc9b2dc3fa6c6fea668b5a00a7b7ba4274c86058c87f60096be",1826)}
out={}
for hz,(stem,pin,n) in PINS.items():
    p=Path("experiments-local",stem,"a","private_predictions.npz")
    assert sha256(p.read_bytes()).hexdigest()==pin
    with np.load(p,allow_pickle=False) as d:
        t=d["t"].astype("datetime64[s]");assert len(t)==n and (t[1:]>t[:-1]).all() and t.max()<np.datetime64("2022-01-01")
        prior,y=d["prior"],d["y"];w=np.where(y,.5/y.sum(),.5/(~y).sum());r={}
        for k,front in (("long","cross"),("short","front_short"),("early","front_early")):
            x=d[front];b=d["duration_"+k];a=x>prior;c=b>prior
            v=(a==y).astype(int)-(c==y).astype(int)
            r[k]=dict(non_identical_prob=int((x!=b).sum()),different_decisions=int((a!=c).sum()),abs_mean=float(np.abs(x-b).mean()),
                      abs_max=float(np.abs(x-b).max()),balanced_delta=float(w@v))
        out[hz]=r
print(json.dumps(out,indent=2,sort_keys=True))
