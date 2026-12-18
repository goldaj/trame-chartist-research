"""One-step causal online expert ratings, maximum switches separately frozen."""
import hashlib
import itertools
import json
from pathlib import Path
import sys
import numpy as np
at=lambda yr:int(np.datetime64(f"{yr}-01-01","s").astype(int))
f=Path(sys.argv[1])
K=("additive","daily","compass","price","volume","delayed","lean")
with np.load(f) as z:
 h=hashlib.sha256()
 for k in z.files:
  h.update(k.encode());h.update(z[k].tobytes())
 assert h.hexdigest()=="9b43ac67c01ec84a4d53fdd4f680b07df83ead3fe0014b1d3eb5f09295ceb7a0"
 t=z["t"];y=z["y"].astype(bool)
 p=np.array([z[k]>z["prior"] for k in K]).T
assert t.min()>=at(2017) and t.max()<at(2022) and (np.diff(t)>0).all()
ok=p==y[:,None]; base=p[:,0]
def ratings(half,extra):
 a=np.zeros(p.shape[1]);count=0.;last=0
 R=[]
 w=2**(-1/half)
 for s in t:
  while last<len(t) and t[last]<=s-(1+extra)*86400:
   a=a*w+ok[last];count=count*w+1;last+=1
  R.append(a/max(1,count))
 return np.array(R)
def segment(r,m,lead):
 ps=p[m];rs=r[m];ix=0;changes=0;ids=[]
 for x in rs:
  j=int(np.argmax(x))
  if j!=ix and x[j]-x[ix]>lead and changes<5:
   ix=j;changes+=1
  ids.append(ix)
 return ps[np.arange(len(ps)),ids],changes,np.bincount(ids,minlength=len(K)).tolist()
def ba(q,a):
 return .5*(q[a].mean()+(~q[~a]).mean())
criteria=[]
for h,l in itertools.product((14,56),(.02,.04)):
 r=ratings(h,0)
 deltas=[];n=[]
 for yr in (2018,2019):
  m=(t>=at(yr))&(t<at(yr+1))
  pred,sw,_=segment(r,m,l)
  deltas.append(ba(pred,y[m])-ba(base[m],y[m]));n.append(sw)
 criteria.append(dict(half=h,lead=l,lifts=deltas,switches=n))
win=[x for x in criteria if min(x["lifts"])>1e-12]
chosen=max(win,key=lambda x:(min(x["lifts"]),-sum(x["switches"]),x["half"],x["lead"])) if win else None
m=t>=at(2020);assert m.sum()==731
Y=y[m];B=base[m];T=t[m]
def out(p,sw,ids):
 flips=p!=B
 D=(p==Y).astype(int)-(B==Y)
 rng=np.random.default_rng(184612)
 ix=(rng.integers(len(Y),size=(2048,-(-len(Y)//7),1))+np.arange(7))%len(Y)
 ix=ix.reshape(2048,-1)[:,:len(Y)]
 yd=Y[ix];v=D[ix]
 ci=np.quantile(.5*(((yd*v).sum(1)/yd.sum(1))+((~yd*v).sum(1)/(~yd).sum(1))),[.025,.975])
 return dict(ba=ba(p,Y),delta=ba(p,Y)-ba(B,Y),ci=ci.tolist(),identities=sw,
  repairs=int((flips&(p==Y)).sum()),harms=int((flips&(p!=Y)).sum()),active=ids,
  years={k:ba(p[T>=at(2021)] if k==2021 else p[T<at(2021)],Y[T>=at(2021)] if k==2021 else Y[T<at(2021)]) for k in (2020,2021)})
P={"TWIN":out(B,0,[len(B)]+[0]*6)}
for lag in (0,7):
 if chosen:
  q,sw,ids=segment(ratings(chosen["half"],lag),m,chosen["lead"])
 else:
  q,sw,ids=B,0,[len(B)]+[0]*6
 P[f"mature_lag_{lag}"]=out(q,sw,ids)
print(json.dumps(dict(train=criteria,fitted=chosen,monitor=P),indent=2))
