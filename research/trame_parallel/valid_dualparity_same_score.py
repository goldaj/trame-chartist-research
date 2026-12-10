"""Paired decision audit of synchronous and lagged parity."""
from pathlib import Path
import numpy as np
import sys,json

def calc(path):
    ref=json.loads(path.with_name("metrics.json").read_text())["pooled"]["scores"]
    with np.load(path) as a:
        t,y,prior=(a[k] for k in ("t","y","prior"));assert t.max()<1640995200 and len(set(t.tolist()))==len(t)
        b,c,q=(a[k]>prior for k in ("base","cross","lag_long"))
        def ba(x):
            return float(.5*((x[y==0]==0).mean()+(x[y==1]==1).mean()))
        for k,z in zip(("base","cross","lag_long"),(b,c,q)):assert abs(ba(z)-ref[k]["ba"])<1e-12
        out={}
        for name,x,z in (("primary_vs_lag",c,q),("primary_vs_base",c,b),("lag_vs_base",q,b)):
            xx=x==y;zz=z==y
            out[name]={int(k):dict(n=int((y==k).sum()),better=int(((y==k)&xx&~zz).sum()),worse=int(((y==k)&~xx&zz).sum())) for k in (0,1)}
        return dict(n=len(t),cross_lag_disagree=int((c!=q).sum()),scores_delta=ba(c)-ba(q),
                    matrices=out)
if __name__=="__main__":
    print(json.dumps({k:calc(Path(v)) for k,v in zip(("h1","d1"),sys.argv[1:])},sort_keys=True,indent=2))
