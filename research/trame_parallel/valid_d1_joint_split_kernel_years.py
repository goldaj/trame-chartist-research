"""Matched sensitivity of extra kernel features, no fit."""
import json,sys,numpy as np
def run(path):
    d=np.load(path);t,y,p=(d[k] for k in ("t","y","prior"));y=y.astype(bool)
    years=t.astype("datetime64[s]").astype("datetime64[Y]").astype(int)+1970
    assert len(t)==1826 and list(np.unique(years))==list(range(2017,2022))
    w=np.where(y,.5/y.sum(),.5/(~y).sum());out={}
    for train in ("long","short"):
        a=f"front_{train}_128"
        for b in (f"front_{train}_0","cross" if train=="long" else f"front_{train}_32",f"lag_{train}_128","base"):
            pred=d[a]>p; ref=d[b]>p; z=(pred==y).astype(int)-(ref==y).astype(int)
            vals={int(yr):float(100*(w[years==yr]*z[years==yr]).sum()) for yr in np.unique(years)}
            assert np.isclose(sum(vals.values()),100*(w*z).sum())
            out[a+"__"+b]=dict(delta_pp=sum(vals.values()),by_year_pp=vals,
              better=int((z==1).sum()),worse=int((z==-1).sum()),correct_rate=float(w[pred==y].sum()))
    return dict(n=len(t),contrasts=out)
if __name__=="__main__":print(json.dumps(run(sys.argv[1]),sort_keys=True,indent=2))
