"""Sensitivity of the matched BTC/PAXG vs BTC/USDT difference."""
import json
import sys
import numpy as np

def audit(path):
    z=np.load(path)
    avail=z["support"].astype(bool)
    t,y,p,q,u,g=[z[k][avail] for k in ("t","y","prior","base","usd","cross")]
    assert len(t)==321 and str(t[-1].astype("datetime64[s]"))<"2022"
    assert np.all(t[:-1]<t[1:]) and y.dtype==bool
    months=t.astype("datetime64[s]").astype("datetime64[M]")
    x=u>p;v=g>p;b=q>p
    def ba(h,mask):
        yy=y[mask];hh=h[mask]
        assert yy.any() and (~yy).any()
        return float(.5*(hh[yy].mean()+hh[~yy].mean()))
    d=[]
    for mo in np.unique(months):
        m=months!=mo
        d.append(ba(v==y,m)-ba(x==y,m))
    full=np.ones(len(t),bool)
    switched=x!=v
    return dict(n=len(t),blocks=len(d),minimum=min(d),maximum=max(d),negative=sum(s<0 for s in d),
                gold_right=int((switched&(v==y)).sum()),usd_right=int((switched&(x==y)).sum()),
                full_gold=ba(v==y,full),full_usd=ba(x==y,full),full_base=ba(b==y,full))

if __name__=="__main__":print(json.dumps(audit(sys.argv[1]),sort_keys=True,indent=2))
