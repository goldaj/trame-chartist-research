"""Paired annual audit of frozen D1-944 forecasts, no fit."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
def run(p):
    assert sha256(p.read_bytes()).hexdigest()=="cda10ce2997e6650b4fdc697468f058fb4bffd6753d66944e341986d40c11029"
    with np.load(p,allow_pickle=False) as t:
        dates=t["t"].astype("datetime64[s]")
        assert len(dates)==1826 and dates.min()>=np.datetime64("2017-01-01") and dates.max()<np.datetime64("2022-01-01")
        assert (np.diff(dates)==np.timedelta64(1,"D")).all()
        y=t["y"]; prior=t["prior"]
        out={}
        cand=t["cross"]>prior
        years=dates.astype("datetime64[Y]")
        for name in ("base","duration_long","duration_short","quart_long"):
            z=t[name]>prior
            a={}
            for year in np.unique(years):
                q=years==year; r=y[q];c=cand[q];b=z[q]
                w=np.where(r,.5/r.sum(),.5/(~r).sum())
                diff=(c==r).astype(int)-(b==r).astype(int)
                a[str(year)]=dict(n=len(r),balanced_delta=float(w@diff),repairs=int((diff>0).sum()),harms=int((diff<0).sum()))
            out[name]=a
    return out
if __name__=="__main__":print(json.dumps(run(Path(sys.argv[1])),indent=2,sort_keys=True))
