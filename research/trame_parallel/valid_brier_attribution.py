"""Explain simultaneous Brier improvements and losses of balanced accuracy."""
import argparse
import json
import numpy as np

def audit(f,n,control):
    a=np.load(f)
    t,y,p,q=[a[k] for k in ("t","y","prior","base")]
    ds=t.astype("datetime64[s]")
    assert len(t)==len(np.unique(t))==n and str(ds[0])>="2017" and str(ds[-1])<"2022"
    assert y.dtype==bool
    w=np.where(y,.5/y.sum(),.5/(~y).sum())
    out={}
    base=q>p
    for key in ("cross",control):
        v=a[key];flip=(v>p)!=base
        d=(q-y)**2-(v-y)**2
        ok=base==y
        arms=[("same",~flip),("repair",flip & ~ok),("harm",flip & ok)]
        stats={k:dict(n=int(m.sum()),brier_gain=float(d[m].sum()/n),balanced_mass=float(w[m].sum()),
                      median_base_margin=float(np.median(np.abs(q[m]-p[m]))) if m.any() else None)
               for k,m in arms}
        assert np.isclose(sum(g["brier_gain"] for g in stats.values()),d.mean())
        out[key]=dict(parts=stats,brier_gain=float(d.mean()),ba_gain=float(w[flip&~ok].sum()-w[flip&ok].sum()))
    return out

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("h1");p.add_argument("d1")
    a=p.parse_args()
    print(json.dumps({"H1":audit(a.h1,43800,"lag_long"),"D1":audit(a.d1,1826,"reverse_long")},sort_keys=True,indent=2))
