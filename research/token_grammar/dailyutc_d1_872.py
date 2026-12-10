"""Reproduce the specified daily models after changing only the clock adapter."""
from pathlib import Path
import json,sys
import numpy as np
from research.token_grammar import ranktear_d1_864 as a,twoparse_d1_865 as b
from research.token_grammar import twoparseopen_d1_866 as c,hullgate_d1_867 as d
ITEMS=((864,a,"make_days","ranktear864"),(865,b,"make_days","twoparse865"),
       (866,c,"make_days","twoparseopen866"),(867,d,"make","hullgate867"))
def clock(fn):
    def utc(t,p,end):
        return fn(t-3600,p,end)
    return utc
def run(base):
    out={}
    for n,mod,name,old in ITEMS:
        v=getattr(mod,name)
        setattr(mod,name,clock(v))
        try:mod.run(base/str(n))
        finally:setattr(mod,name,v)
        olddir=Path("experiments-local")/old/"one"
        newdir=base/str(n)
        o=np.load(olddir/"private_predictions.npz")
        p=np.load(newdir/"private_predictions.npz")
        assert all(np.array_equal(o[k],p[k]) for k in ("t","y","prior","base"))
        m=json.loads((newdir/"metrics.json").read_text())
        primary=m["pooled"]["scores"]["cross"]
        out[n]=dict(n=len(p["t"]),previous=json.loads((olddir/"metrics.json").read_text())["pooled"]["scores"]["cross"],
             corrected=primary,reference=m["pooled"]["scores"]["base"],
             changed=int(np.sum((p["cross"]>p["prior"])!=(o["cross"]>o["prior"]))),
             ci95=m["pooled"]["paired_month"]["cross-base"]["ci95"],all_arms=m["pooled"]["scores"])
    (base/"aggregated.json").write_text(json.dumps(out,indent=2,sort_keys=True)+"\n")
if __name__=="__main__":run(Path(sys.argv[1]))
