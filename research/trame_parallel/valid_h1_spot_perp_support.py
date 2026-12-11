"""Eligible synchronized hour pairs without consulting target values."""
import json,sys,numpy as np
from pathlib import Path
from research.trame_parallel.world_perp_spot_panel_2020_2021 import MONTHS,load
def run(path):
    t=np.load(path)["t"]; o=t-3600
    assert len(t)==43800 and t.max()<1640995200
    datasets=[]
    for f in ("crossvenue02","perp_flow_2020_2021"):
        book={}
        for m in MONTHS:
            p,a=load(Path(f),m)
            assert not set(a)&set(book);book.update(a)
        datasets.append(book)
    # Loader keys are opening time in ms; use close at origin−1h and −2h.
    starts=(o[:,None]-np.array([3,2])[None,:]*3600)*1000
    assert (starts/1000+3600+300<o[:,None]).all()
    values=[np.array([[a.get(j,np.nan) for j in v] for v in starts]) for a in datasets]
    ok=np.isfinite(values[0]).all(1)&np.isfinite(values[1]).all(1)
    g=lambda y:(y>.05).astype(int)-(y<-.05).astype(int)
    s,p=map(g,values);o0=s*p<0
    confirmed=o0.all(1)&(s[:,0]==s[:,1])
    assert not (confirmed&~o0[:,-1]).any()
    yr=o.astype("datetime64[s]").astype("datetime64[Y]").astype(int)+1970
    return {int(y):dict(n=int(((yr==y)&ok).sum()),oppo=int(((yr==y)&ok&o0[:,-1]).sum()),
      confirmed=int(((yr==y)&ok&confirmed).sum()),spot_up=int(((yr==y)&ok&confirmed&(s[:,-1]>0)).sum())) for y in (2020,2021)}
if __name__=="__main__":print(json.dumps(run(sys.argv[1]),sort_keys=True,indent=2))
