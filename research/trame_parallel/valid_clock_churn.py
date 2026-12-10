"""Diagnose migration of frozen predictions at an explicit clock correction."""
import json,sys
from pathlib import Path
import numpy as np
def compare(old,new):
    a,b=(np.load(x) for x in (old,new))
    assert all(np.array_equal(a[k],b[k]) for k in ("t","y","prior","base"))
    y=a["y"];p=a["prior"]
    year=a["t"].astype("datetime64[s]").astype("datetime64[Y]").astype(int)+1970
    assert set(year)==set(range(2017,2022))
    ans={}
    for k,j in [("total",np.ones(len(y),bool)),*((str(z),year==z) for z in range(2017,2022))]:
        v,w=(x["cross"][j] for x in (a,b));yy=y[j];pp=p[j]
        pre,post=(v>pp)==yy,(w>pp)==yy
        r=(~pre)&post;h=pre&(~post)
        ba=lambda h:float(.5*(h[yy].mean()+h[~yy].mean()))
        ans[k]=dict(n=int(j.sum()),repairs=int(r.sum()),harms=int(h.sum()),
            added_false_positives=int((h&~yy).sum()),added_false_negatives=int((h&yy).sum()),
            delta_ba=ba(post)-ba(pre),delta_brier=float(np.mean((w-yy)**2)-np.mean((v-yy)**2)))
    return ans
if __name__=="__main__":
    print(json.dumps({h:compare(*sys.argv[j:j+2]) for h,j in (("H1",1),("D1",3))},indent=2,sort_keys=True))
