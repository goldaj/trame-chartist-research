"""Price-source coverage of 2- and 3-moment returns, no fitting."""
import json
from pathlib import Path
from hashlib import sha256
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
from research.token_grammar.repair_h1_1053 import cuts
KEYS={"H1":("repair_h1_1053","a804addc33973c2334652dfbd65bf26cb722e83a37fed3349bce1f4a29c93eb9",43800,3*tr.H1),
      "D1":("repair_d1_953","53f7bb82d174a449e03cb0736477e1753af8aedc308099afdc9ca3b642b9e15e",1826,2*tr.DAY)}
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
    a,b,c,z=cuts(w)
    assert (a>0).sum()=={"H1":12244,"D1":438}[hz]
    bins=[0,0,0];delay=0;groups={}
    for i in np.flatnonzero(a):
        l=int(a[i]);m=int(z[i,l-1,0]);u=w[i,:l]
        pos=(np.flatnonzero(u>0)+1).tolist();neg=set((np.flatnonzero(u<0)+1).tolist())
        pair=[x for x in pos if x-m in neg];assert len(pair)==1
        mid2=2*pair[0]-m
        t0=(mid2-2)/(2*(l-1))
        bins[min(2,int(3*t0))]+=1
        groups.setdefault((l,m,len(pos)),set()).add(mid2)
        delay+=int(a[i]>b[i])
    out[hz]=dict(n=n,closures=int((a>0).sum()),first_third=bins[0],middle=bins[1],last_third=bins[2],
                 groups=len(groups),groups_with_distinct_midpoints=sum(len(g)>1 for g in groups.values()),delayed_vs_any=delay)
print(json.dumps(out,indent=2,sort_keys=True))
