import json,sys
from hashlib import sha1,sha256
from pathlib import Path
import numpy as np
b=Path(sys.argv[1]).read_bytes()
assert sha1(f"blob {len(b)}\0".encode()+b).hexdigest()=="10c6180e85ec6d893f128f902da9568d4825835b"
B={"__name__":"__frozen__"};exec(b,B)
c,a=B["read"]("H1",Path("input"),3600);keep=c<int(np.datetime64("2022-01-01","s").astype("int64"));c=c[keep];a=a[keep]
assert sha256(c.astype("<i8").tobytes()+a.astype("<f8").tobytes()).hexdigest()==B["PIN"]
t,h,y,p,thr,test,ok,tr,F,amp,valid=B["load_all"]("D1",c,a)
assert h==86400 and np.all(t%h==0)
keys=t[:,None]-np.arange(1,8)*h
idx,exists=B["exact"](t,keys)
ready=(exists&valid[idx]).all(1)
assert np.all(keys[ready]<=t[ready,None]-h)
med=float(np.median(amp[tr&valid]))
def scale(A):
 E=np.maximum(.001,np.median(A[idx],axis=1))
 return np.where(ready,E,med)
sc0=scale(amp)
prev,present=B["exact"](t,t-h)
def design(A,relative):
 sc=scale(A) if relative else np.ones(len(t))
 r=A/sc
 fit=tr&valid&ready
 q=np.quantile(r[fit],[1/3,2/3])
 tok=np.digitize(r,q)
 proto=np.array([np.median(r[fit&(tok==k)]) for k in range(3)])
 return sc,tok,proto
def replay(A,relative,up,loss="mse"):
 sc,tok,value=design(A,relative)
 ctx=np.where(present&valid[prev]&ready[prev],tok[prev]+1,0)
 init=tr&valid&ready
 C=np.ones((4,3))
 np.add.at(C,(ctx[init],tok[init]),1)
 out=np.full(len(t),med)
 ind=np.flatnonzero(test)
 for i,j in enumerate(ind):
   if up and i:
     k=ind[i-1]
     assert t[k]<t[j] and t[k]<=t[j]-h
     if valid[k] and ready[k]:C[ctx[k],tok[k]]+=1
   if ready[j]:
     f=C[ctx[j]]
     out[j]=((f@value)/f.sum() if loss=="mse" else value[np.argmax(2*np.cumsum(f)>=f.sum())])*sc[j]
 return out
arms={"median_train":np.full(len(t),med),"median7":sc0}
for rel in [False,True]:
 for up in [False,True]:
  arms[("relative" if rel else "absolute")+("_online" if up else "_frozen")]=replay(amp,rel,up)
for rel in [False,True]:
 for up in [False,True]:
  arms[("relative" if rel else "absolute")+("_online" if up else "_frozen")+"_median"]=replay(amp,rel,up,"mae")
e0=int(np.datetime64("2021-01-01","s").astype("int64"))
amp0=amp.copy();amp0[t>=e0]*=3
np.testing.assert_equal(arms["relative_online"][t<=e0],replay(amp0,True,True)[t<=e0])
out={}
for year in (2020,2021):
 d=lambda z:int(np.datetime64(f"{z}-01-01","s").astype("int64"))
 k=test&valid&(t>=d(year))&(t<d(year+1));Y=amp[k]
 base=np.abs(arms["median7"][k]-Y)
 ref=np.abs(arms["median_train"][k]-Y)
 g=t[k].astype("datetime64[s]").astype("datetime64[M]")
 M=np.array([g==v for v in np.unique(g)],int)
 I=np.random.default_rng(20261216).integers(len(M),size=(4000,len(M)))
 den=M.sum(1)[I].sum(1)
 out[year]=dict(total=int(k.sum()),ready=int((k&ready).sum()),arms={})
 for key,a0 in arms.items():
  delta=a0[k]-Y
  mae=np.abs(delta).mean()
  out[year]["arms"][key]=dict(distinct_points=int(len(np.unique(a0[k]))),mae_bp=float(1e4*mae),rmse_bp=float(1e4*np.sqrt((delta**2).mean())),gain_vs_median7_pct=float(100*(1-mae/base.mean())),gain_vs_train_bp=float(1e4*(ref.mean()-mae)),gain_ci=(np.quantile(1e4*(M@(ref-np.abs(delta)))[I].sum(1)/den,[.025,.975])).tolist())
assert abs(out[2020]["arms"]["relative_online"]["mae_bp"]-199.68487949252057)<1e-10
assert abs(out[2021]["arms"]["absolute_online"]["mae_bp"]-211.50156100352177)<1e-10
print(json.dumps(out,indent=2))
