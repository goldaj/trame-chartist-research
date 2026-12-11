from pathlib import Path
import json,sys,numpy as np
from research.token_grammar import kendall_wide_h1_1117 as kh,kendall_wide_d1_1017 as kd
from research.token_grammar import homometric_adjacent_lags_h1_1119 as hh,homometric_adjacent_lags_d1_1019 as hd

def one(m,s,n,offset):
 p=Path("experiments-local")/m.__name__.split(".")[-1]/s/"private_predictions.npz"
 with np.load(p,allow_pickle=False) as x:
    t,y,prior,q=(x[k] for k in ("t","y","prior","base"))
    assert y.dtype==bool and len(t)==n and np.all(t<1640995200)
    ht,hx=m.read("H1",Path("input"),m.tr.H1)
    _,complete,active=m.make(ht,hx,t-offset)
    assert np.all(complete)
    return y,prior,q,active
def calc(y,p,q,routes):
 w=np.where(y,.5/y.sum(),.5/(~y).sum())
 right=(q>p)==y;base=w[right].sum()
 out={}
 for name,z in routes.items():
    opportunities=z&~right
    out[name]=dict(n=int(z.sum()),reference=float(base),errors_available=int(opportunities.sum()),oracle_ceiling=float(base+w[opportunities].sum()),weight_active=float(w[z].sum()))
 return out
def one_period(a,b,n,offset):
 y,p,q,u=one(a,sys.argv[1],n,offset);v,o,r,z=one(b,sys.argv[1],n,offset)
 assert all(np.array_equal(x,c) for x,c in [(y,v),(p,o),(q,r)])
 return calc(y,p,q,dict(kendall=u,adjacent_peaks=z,union=u|z,intersection=u&z))
print(json.dumps(dict(H1=one_period(kh,hh,43800,3*3600),D1=one_period(kd,hd,1826,2*86400)),indent=2,sort_keys=True))

