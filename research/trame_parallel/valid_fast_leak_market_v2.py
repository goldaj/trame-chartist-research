"""Price-source coverage of 2- and 3-moment returns, no fitting."""
import json
from pathlib import Path
from hashlib import sha256
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
KEYS={"H1":("leak_h1_1051","c3664a50ae38124305f05191a16295b820636a995f70c57c1ceb9f65a2fa68e0",43800,3*tr.H1),
      "D1":("leak_d1_951","2f4587c91333ad1f406347fbafc24f1cd8f43bb897e87dfb9900ab87dc19adf0",1826,2*tr.DAY)}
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
    slow=np.zeros(n,int);fast=slow.copy();last=slow.copy();f=slow.copy();q=slow.copy()
    ready=f.astype(bool);plain=ready.copy()
    saved=0
    for j,z in enumerate(w.T,1):
        slow=np.sign(slow)*(3*np.abs(slow)//4)+8*z
        fast=np.sign(fast)*(np.abs(fast)//4)+8*z
        a=np.sign(slow);b=np.where(z!=0,z,last)
        assert np.array_equal(b,np.sign(fast))
        ready|=a*b>0;plain|=a*z>0
        f[(f==0)&ready&(a*b<0)]=j;q[(q==0)&plain&(a*z<0)]=j
        last=z
    assert (f>0).sum()=={"H1":43704,"D1":1817}[hz]
    closed=f>0
    hold=closed&(w[np.arange(n),np.maximum(f-1,0)]==0)
    out[hz]=dict(n=n,closures=int(closed.sum()),closures_on_carry=int(hold.sum()),changed_if_no_carry=int(np.sum(f!=q)),plain_count=int(np.sum(q>0)))
print(json.dumps(out,indent=2,sort_keys=True))
