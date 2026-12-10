"""Sensitivity to removing one month; fixed private predictions only."""
import sys,json
import numpy as np
from pathlib import Path
CANDS=("cross","cross_any","echo","lag","last")
def audit(path):
    with np.load(path) as a:
        t,y,prior=(a[n] for n in ("t","y","prior"))
        assert len(t)==len(set(t.tolist())) and t.max()<1640995200 and t.min()>=1609459200
        m=t.astype("datetime64[s]").astype("datetime64[M]")
        distinct=np.unique(m);assert len(distinct)==12
        def ba(pred,mask):
            v=pred>prior
            return float(.5*(v[mask&(y==1)].mean()+(~v[mask&(y==0)]).mean()))
        out={}
        scores=json.loads(path.with_name("metrics.json").read_text())["matched"]["scores"]
        assert all(abs(ba(a[k],np.ones(len(t),dtype=bool))-scores[k]["ba"])<1e-12 for k in ("base",*CANDS))
        for name in CANDS:
            p=a[name];base=a["base"]
            leave=[ba(p,m!=k)-ba(base,m!=k) for k in distinct]
            month=[ba(p,m==k)-ba(base,m==k) for k in distinct]
            out[name]=dict(positive_months=sum(x>1e-12 for x in month),
                negative_months=sum(x< -1e-12 for x in month),
                leave_positive=sum(x>1e-12 for x in leave), leave_min=min(leave),leave_max=max(leave))
        return out
if __name__=="__main__":
    print(json.dumps({k:audit(Path(v)) for k,v in zip(("h1","d1"),sys.argv[1:])},sort_keys=True,indent=2))
