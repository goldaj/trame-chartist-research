"""Measure paired differences between fixed grids on the two frozen forecasts."""
import json
from pathlib import Path
from hashlib import sha256
import numpy as np
PINS={"H1":("rationalgrid_h1_1045","a96124aef5af113c78019e8c7087b6f16a4514130527f665e077a71264f46cc5",43800),
      "D1":("rationalgrid_d1_945","10cdb0c251f29e63e88be68316319ba3ec66b001c8b3b7bafffee9693521485e",1826)}
out={}
for hz,(p,h,n) in PINS.items():
    f=Path("experiments-local",p,"a","private_predictions.npz")
    assert sha256(f.read_bytes()).hexdigest()==h
    with np.load(f,allow_pickle=False) as z:
        t=z["t"].astype("datetime64[s]");assert len(t)==n and (t[1:]>t[:-1]).all() and t.max()<np.datetime64("2022-01-01")
        prior,y=z["prior"],z["y"]
        w=np.where(y,.5/y.sum(),.5/(~y).sum())
        u=z["cross"];a=u>prior
        cases={}
        for k in ("mediant_long","matched_long","base"):
            v=z[k];b=v>prior
            delta=(a==y).astype(int)-(b==y).astype(int)
            cases[k]=dict(flips=int((a!=b).sum()),gained=int((delta>0).sum()),lost=int((delta<0).sum()),
                balanced_delta=float(w@delta),mean_absolute_probability_gap=float(np.abs(u-v).mean()))
        out[hz]=cases
print(json.dumps(out,indent=2,sort_keys=True))
