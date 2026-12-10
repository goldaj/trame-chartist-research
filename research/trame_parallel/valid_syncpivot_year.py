"""Duration-only vs synchronous pivot across years, frozen D1-934 decisions."""
import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr

def audit():
    f=Path("experiments-local/syncpivot_d1_934/a/private_predictions.npz")
    dt,_=tr.daily_record(Path("."),38)
    with np.load(f,allow_pickle=False) as x:
        t,y,p,q=[x[v] for v in ("t","y","prior","base")]
        for k,v in (("t",t),("y",y),("prior",p),("additive",q)):np.testing.assert_equal(dt[k],v)
        assert t.max()<tr.END and len(t)==1826
        year=t.astype("datetime64[s]").astype("datetime64[Y]").astype(str)
        outcome={}
        for fit,key in (("long","cross"),("short","front_short")):
            pred={"base":q>p,"front":x[key]>p,"duration":x["duration_"+fit]>p}
            r={}
            for yr in ["all",*np.unique(year)]:
                s=np.ones(len(t),bool) if yr=="all" else year==yr
                yy=y[s]
                stat=lambda z:float(.5*sum((z[s][yy==k]==yy[yy==k]).mean() for k in (0,1)))
                a={k:stat(v) for k,v in pred.items()}
                changed=(pred["front"][s]!=pred["duration"][s])
                r[yr]=dict(ba=a,front_vs_duration=int(changed.sum()),
                           adds=int((changed&(pred["front"][s]==yy)).sum()),
                           loses=int((changed&(pred["duration"][s]==yy)).sum()))
            outcome[fit]=r
    return {"by_year":outcome,"sha256":sha256(f.read_bytes()).hexdigest()}
if __name__=="__main__":print(json.dumps(audit(),sort_keys=True,indent=2))
