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
j,v=B["exact"](t,t[:,None]-np.arange(7,0,-1)*h)
hours=t[:,None]-h-np.arange(24,-1,-1)*3600
ij,hv=B["exact"](c,hours)
ready=(v&valid[j]).all(1)&valid&hv.all(1)
fit=tr&ready
assert (t[j[ready]]<=t[ready,None]-h).all()
assert (c[ij[ready]]<=t[ready,None]-h).all()
bars=np.diff(np.log(a[ij,3]),axis=1)
sq=bars**2
scale={"rv24":np.maximum(.001,np.sqrt(sq.sum(1))),"rv6":np.maximum(.001,2*np.sqrt(sq[:,-6:].sum(1)))}
sc=np.median(amp[j],axis=1)
def pred(A,sc0,online):
 g=np.log(np.median(A[fit]/sc0[fit]))
 ind=np.flatnonzero(test&ready)
 out=np.full(len(t),np.nan)
 for k,i in enumerate(ind):
  out[i]=sc0[i]*np.exp(g)
  if online:
   if k+1<len(ind):assert t[i]<=t[ind[k+1]]-h
   g=np.clip(g+.01*np.sign(A[i]-out[i]),-5.,5.)
 return out
arms={"train_global":np.full(len(t),np.median(amp[fit])),"rolling7":sc}
e0=int(np.datetime64("2021-01-01","s").astype("int64"))
am=amp.copy();am[t>=e0]*=3
for name,s in scale.items():
 for o in (False,True):
  k=name+("_online" if o else "_frozen")
  arms[k]=pred(amp,s,o)
  np.testing.assert_equal(arms[k][t<=e0],pred(am,s,o)[t<=e0])
out={}
for year in (2020,2021):
 sel=test&ready&(t.astype("datetime64[s]").astype("datetime64[Y]")==np.datetime64(str(year),"Y"))
 yy=amp[sel];cl=y[sel];good=(p[sel]>thr[sel])==cl
 g=t[sel].astype("datetime64[s]").astype("datetime64[M]")
 M=np.array([g==v for v in np.unique(g)],int)
 I=np.random.default_rng(20261216).integers(len(M),size=(4000,len(M)))
 den=M.sum(1)[I].sum(1)
 B0=np.abs(arms["rolling7"][sel]-yy)
 r={}
 for k,u in arms.items():
  delta=u[sel]-yy;err=np.abs(delta)
  r[k]=dict(mae_bp=float(1e4*err.mean()),rmse_bp=float(1e4*np.sqrt(np.mean(delta**2))),mae_gain_pct=float(100*(1-err.mean()/B0.mean())),ci_mae_gain_bp=np.quantile(1e4*(M@(B0-err))[I].sum(1)/den,[.025,.975]).tolist())
 out[year]=dict(n=int(sel.sum()),twin_ba_pct=float(50*(good[cl].mean()+good[~cl].mean())),arms=r)
print(json.dumps(out,indent=2))
