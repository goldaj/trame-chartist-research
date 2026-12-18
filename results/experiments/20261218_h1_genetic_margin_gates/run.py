#!/usr/bin/env python3
"""Frozen H+1 disagreement gate: genetic vs same-budget random search."""
import hashlib
import json
import sys
from pathlib import Path
import numpy as np
bank=Path(sys.argv[1])
assert hashlib.sha256(bank.read_bytes()).hexdigest()=="a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01"
yr=lambda s:int(np.datetime64(f"{s}-01-01","s").astype(int))
names=("cut","hour","whole","min1","min5","only_shape","only_h1","min15")
with np.load(bank) as npz:
 t,y,pr=[npz[k] for k in ("t","y","prior")]
 V=np.stack([npz[k] for k in names],axis=1)
assert t.max()<yr(2022)
keep=t>=yr(2019)
t,y,pr,V=[a[keep] for a in (t,y,pr,V)]
tr=t<yr(2020)
assert tr.sum()==8760 and (~tr).sum()==17520
assert np.isfinite(V).all() and (V>=0).all() and (V<=1).all()
def logit(p):
 p=np.clip(p,1e-8,1-1e-8)
 return np.log(p/(1-p))
M=logit(V)-logit(pr)[:,None]
Pred=M>0
ref=Pred[:,0]
week=(t//86400+3)%7>=5
phase=((t//3600)%24)//6
dims=(7,4,4,7)
# Cutoffs fitted once on all TRAIN inputs only. There is no label fitting in
# the percentile calculation; validation objective uses three chronological bins.
oq=(.20,.40,.65,1.0);iq=(0.0,.25,.5,.75)
baseq=np.quantile(np.abs(M[tr,0]),oq)
confq=np.quantile(np.abs(M[tr,1:])-np.abs(M[tr,0])[:,None],iq,axis=0)
folds=np.array_split(np.flatnonzero(tr),3)
def gate(g,ix):
 k,a,b,c=g
 if c==0: clock=True
 elif c<=4: clock=phase[ix]==c-1
 else: clock=week[ix]==(c==6)
 return ((Pred[ix,k+1]!=ref[ix]) & (np.abs(M[ix,0])<=baseq[a]) &
         ((np.abs(M[ix,k+1])-np.abs(M[ix,0]))>=confq[b,k]) & clock)
def ba(p,q):
 return (p[q].mean()+(~p[~q]).mean())/2
def value(g):
 deltas=[];n=0
 for ix in folds:
  z=gate(g,ix)
  pred=np.where(z,Pred[ix,g[0]+1],ref[ix])
  deltas.append(ba(pred,y[ix])-ba(ref[ix],y[ix]))
  n+=int(z.sum())
 if n<12:return (-1.0,-1.0,0)
 return (min(deltas),float(np.mean(deltas)),-n)
def search(seed,evolve):
 rng=np.random.default_rng(seed)
 seq=list(np.ndindex(*dims));seen={}; pop=[]
 def fresh():
  while True:
   g=seq[int(rng.integers(len(seq)))]
   if g not in seen:return g
 for a in range(192):
  g=None
  if evolve and a>=16 and a%5:
   pool=sorted(pop,key=lambda z:(seen[z],z),reverse=True)[:12]
   for _ in range(8):
    u=list(pool[int(rng.integers(len(pool)))])
    j=int(rng.integers(len(dims)));u[j]=int(rng.integers(dims[j]));u=tuple(u)
    if u not in seen:g=u;break
  if g is None:g=fresh()
  seen[g]=value(g);pop.append(g)
 g=max(pop,key=lambda z:(seen[z],z))
 return g,seen[g],len(seen)
def measure(g):
 ix=np.flatnonzero(~tr)
 z=gate(g,ix);p=np.where(z,Pred[ix,g[0]+1],ref[ix]);ans=y[ix];b=ref[ix]
 wins=p==ans
 delta=wins.astype(int)-(b==ans)
 days=t[ix]//86400;_,idx=np.unique(days,return_inverse=True)
 den=np.stack([np.bincount(idx,weights=(ans==cl),minlength=max(idx)+1) for cl in (True,False)])
 ds=np.stack([np.bincount(idx,weights=delta*(ans==cl),minlength=max(idx)+1) for cl in (True,False)])
 rng=np.random.default_rng(20261218)
 db=rng.integers(0,max(idx)+1,size=(750,max(idx)+1))
 iv=np.quantile((ds[:,db].sum(-1)/den[:,db].sum(-1)).mean(0),[.025,.975])
 return dict(ba=ba(p,ans),base=ba(b,ans),repairs=int((z&wins).sum()),harms=int((z&~wins).sum()),ci=iv.tolist(),
             years=[ba(p[k],ans[k])-ba(b[k],ans[k]) for k in (t[ix]<yr(2021),t[ix]>=yr(2021))])
out={}
for seed in (104729,19260817,31871,271828,137,72119):
 for typ,mode in (("genetic",True),("random",False)):
  g,obj,n=search(seed,mode); z=measure(g)
  out[f"{typ}/{seed}"]=dict(gene=g,training_objective=obj,budget=n,**z)
print(json.dumps(out,indent=2))
