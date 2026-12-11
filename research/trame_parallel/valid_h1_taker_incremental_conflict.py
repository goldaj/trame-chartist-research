"""Matched error contribution of already fitted H1-1329 arms."""
import json,sys,numpy as np
from pathlib import Path
from research.trame_parallel.world_binance_taker_hourly_panel import load_panel
def run(path):
    d=np.load(path);t,y,p=(d[k] for k in ("t","y","prior"));y=y.astype(bool);o=t-3600
    assert len(t)==26192 and t.max()<1640995200
    a,pins,slots,bad,offgrid=load_panel(Path("crossvenue02"));end=a[:,0].astype(np.int64)//1000+3600
    ix=np.searchsorted(end,o-3600)
    assert np.array_equal(end[ix],o-3600) and (end[ix]+300<o).all()
    z=a[ix];s=np.sign(z[:,4]-z[:,1]);f=2*z[:,9]/z[:,5]-1
    v=(f>.05).astype(int)-(f<-.05).astype(int)
    q=s*v;p0=d["base"]>p;f0=d["fresh_base"]>p;f1=d["cross"]>p
    w=np.where(y,.5/y.sum(),.5/(~y).sum())
    def breakdown(base):
        d=(f1==y).astype(int)-(base==y).astype(int)
        return {k:dict(n=int(g.sum()),changed=int((g&(d!=0)).sum()),correct=int((g&(d==1)).sum()),incorrect=int((g&(d==-1)).sum()),
             delta_pp=float(100*(w[g]*d[g]).sum())) for k,g in (("aligned",q>0),("opposite",q<0),("neutral",q==0))}
    return dict(n=len(t),opportunity_when=breakdown(f0),against_cut=breakdown(p0))
if __name__=="__main__":print(json.dumps(run(sys.argv[1]),sort_keys=True,indent=2))
