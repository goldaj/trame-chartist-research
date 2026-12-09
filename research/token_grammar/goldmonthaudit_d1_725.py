"""D1-725: diagnosis of dated contribution, without fitting or changing D1-724."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
PROTOCOL="5c660df86cbc530903c5c32cd78f1c931d656c29"
def degree(y,g,u):
    assert y.any() and (~y).any()
    return float((g[y]==y[y]).mean()/2+(g[~y]==y[~y]).mean()/2
           -(u[y]==y[y]).mean()/2-(u[~y]==y[~y]).mean()/2)
def part(y,g,u):
    return (((g==y).astype(float)-(u==y))/(2*np.where(y,y.sum(),(~y).sum())))
def check():
    y=np.array([1,0,1,0],bool);g=np.array([1,0,0,1],bool);u=np.array([0,1,0,1],bool)
    np.testing.assert_array_equal(part(y,g,u),[.25,.25,0.,0.])
    assert abs(part(y,g,u).sum()-degree(y,g,u))<1e-14 and degree(y[2:],g[2:],u[2:])==0
def run(path):
    check();data=np.load(path,allow_pickle=False);adj=data["gold_adjustable"]; assert adj.sum()==337
    t,y,p,q,g,u=(data[n][adj] for n in ("t","y","prior","base","gold_cross","usd_cross"))
    assert np.unique(t).size==337 and t.max()<1640995200 and set(y)=={False,True}
    m=t.astype("datetime64[s]").astype("datetime64[M]");months=np.unique(m)
    qq=(m.astype(int)//3)*3
    r={}
    for k,b in (("USDT",u),("TWIN",q)):
        x=(g>p);z=(b>p);w=part(y,x,z);e=g-y;f=b-y
        assert abs(w.sum()-degree(y,x,z))<1e-14
        by={};bs=(e**2-f**2).mean();bias=0.;within=0.
        for j in months:
            k0=m==j;k1=~k0;a=e[k0];d=f[k0]
            bv=k0.mean()*(a.mean()**2-d.mean()**2);wi=k0.mean()*(a.var()-d.var())
            bias+=bv;within+=wi
            by[str(j)]=dict(n=int(k0.sum()),full_lot_contribution=float(w[k0].sum()),skip_month=degree(y[k1],x[k1],z[k1]))
        assert abs(bs-bias-within)<1e-12
        fixes=x==y;bc=z==y
        qu={str(np.datetime64(int(j),"M")):degree(y[qq!=j],x[qq!=j],z[qq!=j]) for j in np.unique(qq)}
        r[k]=dict(delta=float(w.sum()),months=by,skip_quarter=qu,
          brier_delta=float(bs),brier_mean_month_component=float(bias),brier_within_month_component=float(within),
          changes=int(np.sum(x!=z)),repairs=int(np.sum(fixes&~bc)),harms=int(np.sum(~fixes&bc)))
    gc=g>p;uc=u>p;qc=q>p
    print(json.dumps(dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      parent_predictions_sha256=sha256(Path(path).read_bytes()).hexdigest(),origins=len(t),results=r,
      golden_fix_both=int(((gc==y)&(uc!=y)&(qc!=y)).sum())),sort_keys=True,indent=2))
if __name__=="__main__":run(sys.argv[1])
