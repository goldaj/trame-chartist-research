"""Price-source coverage of 2- and 3-moment returns, no fitting."""
import json
from pathlib import Path
from hashlib import sha256
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
KEYS={"H1":("transporttol_h1_1050","2f429c51b8db973029f83f3cbf15d8086e09665d82139022428722d279b0491f",43800,3*tr.H1),
      "D1":("transporttol_d1_950","c7dc6f1afb4d1231e16d9a32d1e478c8a779579ca7d527202955a1cca413eb8e",1826,2*tr.DAY)}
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
    arms={"double":u,"triple":v,"onepct":first(tw&(100*np.abs(b)<=p**3)),"twopct":first(tw&(50*np.abs(b)<=p**3))}
    def metrics(x):
        m=x>0
        return dict(n=int(m.sum()),median_length=float(np.median(x[m])),
                    same_as_prior_double=int((m&(x==u)).sum()),
                    past_fourteen=int((x>=15).sum()))
    out[hz]={k:metrics(a) for k,a in arms.items()}
print(json.dumps(out,indent=2,sort_keys=True))
