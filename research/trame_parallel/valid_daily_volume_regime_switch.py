"""J+1 deterministic, no-label volume regime switch using archived decisions."""
import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
from research.trame_parallel.valid_grammar_routing_coverage_ceiling import D
def compare(a,b,y,m,year):
    da=a==y;db=b==y
    hits=da.astype(np.int16)-db.astype(np.int16)
    def score(sel):
        return float(.5*(hits[sel&y].mean()+hits[sel&~y].mean()))
    ix=np.unique(m,return_inverse=True)[1]
    den=np.stack([np.bincount(ix,weights=~y),np.bincount(ix,weights=y)],axis=1)
    num=np.stack([np.bincount(ix,weights=hits*(~y)),np.bincount(ix,weights=hits*y)],axis=1)
    take=np.random.default_rng(20261211).integers(len(den),size=(12000,len(den)))
    rep=(num[take].sum(1)/den[take].sum(1)).mean(1)
    return dict(delta=score(np.ones(len(y),bool)),ci95=np.quantile(rep,[.025,.975]).tolist(),lower_6_comparisons=float(np.quantile(rep,.05/6)),corrected=int((da&~db).sum()),spoiled=int((~da&db).sum()),exclude_year={str(x):score(year!=x) for x in np.unique(year)})

def gates(t,ht,hx,lag):
    day=t-(2+lag)*tr.DAY
    ends=day[:,None]-tr.DAY*np.arange(25,-1,-1)
    g=ends[:,:,None]-tr.H1*np.arange(23,-1,-1)
    ix=np.minimum(np.searchsorted(ht,g),len(ht)-1)
    vol=hx[ix,4];ok=(ht[ix]==g).all((1,2))&np.isfinite(vol).all((1,2))&(vol>=0).all((1,2))&(vol.sum(axis=2)>0).all(1)
    x=np.abs(np.diff(np.log(np.maximum(vol.sum(axis=2),1e-12)),axis=1))
    # current known move versus 24 earlier absolute changes; ties use price family
    return (x[:,-1]>np.median(x[:,:-1],axis=1))&ok,ok
def run():
    archive=[np.load(Path(d)/"a/private_predictions.npz") for d in D]
    x=archive[0];t=x["t"];y=x["y"].astype(bool);p=x["prior"];b=x["base"]>p
    assert len(t)==1826 and t.max()<1640995200
    for z in archive:
        for k in ("t","y","prior","base"):np.testing.assert_equal(x[k],z[k])
    cnt={k:np.sum([((z[k]>p)!=b) for z in archive],axis=0) for k in ("cross","wick_long")}
    cp=cnt["cross"]>=2;cv=cnt["wick_long"]>=2
    f=Path("input");assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    ht,hx=read("H1",f,tr.H1)
    vf,ok=gates(t,ht,hx,0);vl,ol=gates(t,ht,hx,7);common=ok&ol
    date=t.astype("datetime64[s]");m=date.astype("datetime64[M]");year=date.astype("datetime64[Y]").astype(int)+1970
    f=dict(current=(np.where(vf,cv,cp)&common), lag=(np.where(vl,cv,cp)&common),
           swapped=(np.where(vf,cp,cv)&common), price=cp&common, volume=cv&common)
    bscore=.5*((b&y).sum()/y.sum()+((~b)&(~y)).sum()/(~y).sum())
    w=np.where(y,.5/y.sum(),.5/(~y).sum())
    details={}
    for name,q in f.items():
        pred=b^q
        r=compare(pred,b,y,m,year)
        mass=w[q].sum();repair=w[q&(pred==y)].sum()
        assert abs(r["delta"]-(2*repair-mass))<1e-10
        details[name]=dict(**r,score=bscore+r["delta"],changed=int(q.sum()),weighted_coverage=float(mass),
                           weighted_repair_share=float(repair/mass) if mass else None,perfect_repair_ceiling=float(bscore+mass))
    deltas={k:compare(b^f["current"],b^f[k],y,m,year) for k in f if k!="current"}
    return dict(n=len(t),common=int(common.sum()),gate_high=int((vf&common).sum()),gate_lag_high=int((vl&common).sum()),
                baseline=bscore,details=details,matched_scope_deltas=deltas,fit=False)
if __name__=="__main__":print(json.dumps(run(),indent=2,sort_keys=True))
