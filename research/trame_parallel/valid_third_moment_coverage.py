"""Price-source coverage of 2- and 3-moment returns, no fitting."""
import json
from pathlib import Path
from hashlib import sha256
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
KEYS={"H1":("transporthour_h1_1049","e6fd4d96996248efe1e647e549055b036755ca90433a3b71028c388affcd6fee",43800,3*tr.H1),
      "D1":("transportday_d1_949","e19e17553823e242169264ff69f6464ca511322eb82a874480333b70983ebece",1826,2*tr.DAY)}
f=Path("input");assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
ht,hx=read("H1",f,tr.H1);assert ht.max()<=tr.END
j=np.flatnonzero(ht%tr.DAY==0)
g=j[:,None]-np.arange(23,-1,-1)
keep=(g[:,0]>=0)&(ht[np.maximum(g,0)]==ht[j,None]-tr.H1*np.arange(23,-1,-1)).all(1)
g=g[keep];dd=ht[j[keep]]
out={}
for hz,(stem,pin,n,lag) in KEYS.items():
    p=Path("experiments-local",stem,"a","private_predictions.npz");assert sha256(p.read_bytes()).hexdigest()==pin
    with np.load(p,allow_pickle=False) as z:t=z["t"]
    assert len(t)==n and (t[1:]>t[:-1]).all() and t.max()<tr.END
    if hz=="H1":u,o,c,v,k=ht,hx[:,0],hx[:,3],hx[:,4],tr.H1
    else:u,o,c,v,k=dd,hx[g[:,0],0],hx[g[:,-1],3],hx[g,4].sum(1),tr.DAY
    want=(t-lag)[:,None]-k*np.arange(23,-1,-1)
    j=np.minimum(np.searchsorted(u,want),len(u)-1)
    assert np.array_equal(u[j],want)
    w=np.where(v[j]>0,np.sign(c[j]-o[j]),0).astype(int);p=np.arange(1,25)
    m=np.cumsum(w,1);a=np.cumsum(w*p,1);b=np.cumsum(w*p*p,1)
    live=np.cumsum(abs(w),1)>0;tw=(m==0)&(a==0)&live;th=tw&(b==0)
    def first(x):return np.where(x.any(1),x.argmax(1)+1,0)
    u=first(tw);v=first(th)
    assert int(np.sum(u>0))=={"H1":8114,"D1":300}[hz]
    out[hz]=dict(n=n,double=int(np.sum(u>0)),triple=int(np.sum(v>0)),later=int(np.sum(v>u)),same=int(np.sum((v>0)&(v==u))),
                 median_triple=float(np.median(v[v>0])) if np.any(v>0) else None)
print(json.dumps(out,indent=2,sort_keys=True))
