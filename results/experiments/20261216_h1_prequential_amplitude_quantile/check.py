import json,sys
from hashlib import sha1,sha256
from pathlib import Path
import numpy as np
b=Path(sys.argv[1]).read_bytes()
assert sha1(f"blob {len(b)}\0".encode()+b).hexdigest()=="10c6180e85ec6d893f128f902da9568d4825835b"
B={"__name__":"__frozen__"};exec(b,B)
c,a=B["read"]("H1",Path("input"),3600);keep=c<int(np.datetime64("2022-01-01","s").astype("int64"));c=c[keep];a=a[keep]
assert sha256(c.astype("<i8").tobytes()+a.astype("<f8").tobytes()).hexdigest()==B["PIN"]
t,h,y,p,thr,test,ok,tr,F,amp,valid=B["load_all"]("H1",c,a)
assert h==3600
j,v=B["exact"](t,t[:,None]-np.arange(24,0,-1)*h)
ready=(v&valid[j]).all(1)&valid
fit=tr&ready
assert (t[j[ready]]<=t[ready,None]-h).all()
def design(A):
 hist=A[j]
 sc=np.maximum(1e-4,np.median(hist,axis=1))
 diff=np.diff(hist[:,-3:],axis=1)
 ctx=1+(diff>0).all(1).astype(int)-(diff<0).all(1).astype(int)
 return sc,ctx
def pred(A,use_ctx,online):
 sc,ctx=design(A)
 if not use_ctx: ctx=np.zeros(len(t),int)
 n=3 if use_ctx else 1
 g=np.zeros(n)
 for k in range(n):
  m=fit&(ctx==k)
  assert m.sum()>100
  g[k]=np.log(np.median(A[m]/sc[m]))
 out=np.full(len(t),np.nan)
 ind=np.flatnonzero(test&ready)
 for z,i in enumerate(ind):
  k=ctx[i]
  out[i]=sc[i]*np.exp(g[k])
  if online:
   if z+1<len(ind):assert t[i]<=t[ind[z+1]]-h
   g[k]=np.clip(g[k]+.005*np.sign(A[i]-out[i]),-2.,2.)
 return out
sc,ctx=design(amp)
arms={"train_global":np.full(len(t),np.median(amp[fit])),"rolling24":sc}
for use_ctx in (False,True):
 for online in (False,True):
  arms[("ctx" if use_ctx else "global")+("_online" if online else "_frozen")]=pred(amp,use_ctx,online)
e0=int(np.datetime64("2021-01-01","s").astype("int64"))
am=amp.copy();am[t>=e0]*=3
for z in (False,True):
 for o in (False,True):
  name=("ctx" if z else "global")+("_online" if o else "_frozen")
  np.testing.assert_equal(arms[name][t<=e0],pred(am,z,o)[t<=e0])
out={}
for year in (2020,2021):
 sel=test&ready&(t.astype("datetime64[s]").astype("datetime64[Y]")==np.datetime64(str(year),"Y"))
 yy=amp[sel];cl=y[sel];good=(p[sel]>thr[sel])==cl
 g=t[sel].astype("datetime64[s]").astype("datetime64[M]")
 M=np.array([g==v for v in np.unique(g)],int)
 I=np.random.default_rng(20261216).integers(len(M),size=(4000,len(M)))
 den=M.sum(1)[I].sum(1)
 B0=np.abs(sc[sel]-yy)
 r={}
 for k,u in arms.items():
  delta=u[sel]-yy;err=np.abs(delta)
  r[k]=dict(mae_bp=float(1e4*err.mean()),rmse_bp=float(1e4*np.sqrt(np.mean(delta**2))),mae_gain_pct=float(100*(1-err.mean()/B0.mean())),ci_mae_gain_bp=np.quantile(1e4*(M@(B0-err))[I].sum(1)/den,[.025,.975]).tolist())
 out[year]=dict(n=int(sel.sum()),cut_ba_pct=float(50*(good[cl].mean()+good[~cl].mean())),arms=r)
print(json.dumps(out,indent=2))
