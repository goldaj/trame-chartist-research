import json,sys
from hashlib import sha1,sha256
from pathlib import Path
import numpy as np
b=Path(sys.argv[1]).read_bytes()
assert sha1(f"blob {len(b)}\0".encode()+b).hexdigest()=="10c6180e85ec6d893f128f902da9568d4825835b"
B={"__name__":"__frozen__"};exec(b,B)
c,a=B["read"]("H1",Path("input"),3600);keep=c<int(np.datetime64("2022-01-01","s").astype("int64"));c=c[keep];a=a[keep]
assert sha256(c.astype("<i8").tobytes()+a.astype("<f8").tobytes()).hexdigest()==B["PIN"]
ep=lambda s:int(np.datetime64(s,"s").astype("int64"))
v=(c>=ep("2017-01-01"))&(c<ep("2020-01-01"))
t=c[v];p=a[v,3];h=3600
assert np.all(np.diff(t)>0)
prev,previous=B["exact"](t,t-h)
amp=np.abs(np.log(p)-np.log(p[prev]))
ok=previous&np.isfinite(amp)
idx,found=B["exact"](t,t[:,None]-np.arange(24,0,-1)[None,:]*h)
ready=ok&(found&ok[idx]).all(1)
week,wk=B["exact"](t,t-7*24*h)
usable=ready&wk&ready[week]
fit=usable&(t<ep("2019-01-01"))
test=usable&(t>=ep("2019-01-01"))
assert (t[idx[usable]]<=t[usable,None]-h).all()
cut=np.quantile(amp[fit],[.25,.5,.75])
mag24=np.median(amp[idx],axis=1)
clim=np.quantile(mag24[fit],[1/3,2/3])
def replay(A,kind,online):
 q=np.digitize(A,cut)
 S=np.digitize(np.median(A[idx],axis=1),clim)
 ctx={"recent":S,"week_lag":S[week],"last_amp":q[prev],"flat":np.zeros(len(t),int)}[kind]
 K=np.ones((4,4))
 np.add.at(K,(ctx[fit],q[fit]),1)
 P=np.zeros((len(t),4))
 ii=np.flatnonzero(test)
 for k,i in enumerate(ii):
  j=ctx[i]
  P[i]=K[j]/K[j].sum()
  if online:
   if k+1<len(ii):assert t[i]<t[ii[k+1]]
   K[j,q[i]]+=1
 return P
mut=amp.copy();e=ep("2019-07-01");mut[t>=e]*=3
U={}
for k in ("recent","week_lag","last_amp","flat"):
 for o in (False,True):
  key=k+("_online" if o else "_frozen")
  U[key]=replay(amp,k,o)
  np.testing.assert_equal(U[key][t<=e],replay(mut,k,o)[t<=e])
out={}
for i,z in enumerate([test&(t<e),test&(t>=e)],1):
 val=np.digitize(amp[z],cut)
 month=t[z].astype("datetime64[s]").astype("datetime64[M]")
 M=np.array([month==k for k in np.unique(month)],int)
 I=np.random.default_rng(20261216).integers(len(M),size=(4000,len(M)));den=M.sum(1)[I].sum(1)
 sc={}
 for k,p in U.items():
  g=p[z];right=g.argmax(1)==val
  ref=U["last_amp_"+k.split("_")[-1]][z]
  diff=right.astype(int)-(ref.argmax(1)==val)
  sc[k]=dict(accuracy=float(100*right.mean()),balanced=float(25*sum(right[val==j].mean() for j in range(4))),
    logloss=float(-np.log(g[np.arange(len(val)),val]).mean()),n_pred=np.bincount(g.argmax(1),minlength=4).tolist(),
    ci=np.quantile(100*(M@diff)[I].sum(1)/den,[.025,.975]).tolist())
 out[i]=dict(n=int(z.sum()),sc=sc)
print(json.dumps(dict(train=int(fit.sum()),halves=out),indent=2))
