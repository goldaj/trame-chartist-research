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
ht,hh,hy,hp,hthr,htest,hok,htr,hF,hamp,hvalid=B["load_all"]("H1",c,a)
times=t[:,None]-h-np.arange(47,-1,-1)*hh
j,v=B["exact"](ht,times)
ready=ok&v.all(1)&hvalid[j].all(1)&hok[j].all(1)&np.isfinite(hp[j]).all(1)
assert np.all(ht[j[ready]]<=t[ready,None]-h)
assert np.all(ht[j[ready,-1]]==t[ready]-h)
assert np.all(ht[j[ready,0]]==t[ready]-h-47*hh)
side=(p>thr).astype(int);features={"side":np.eye(2)[side]}
H=hy[j].astype(float);P=hp[j]
E=H-P
Z=dict(mean=E[:,-24:].mean(1),phase=E[:,-12:].mean(1)-E[:,-24:-12].mean(1),truth=H[:,-24:].mean(1),cut=P[:,-24:].mean(1),lag=E[:,:24].mean(1))
for k,x0 in Z.items():
 cuts=np.quantile(x0[tr&ready],[1/3,2/3])
 features[k]=np.eye(6)[3*side+np.digitize(x0,cuts)]
r=y.astype(float)-p
e0=int(np.datetime64("2021-01-01","s").astype("int64"))
alt=np.where(t>=e0,1-y,y).astype(float)-p
arms={"twin":p}
for k,X in features.items():
 for mode in ("expand",):
  q,_=B["stream"](t,h,r,p,X,tr&ready,test,ready,mode)
  mut,_=B["stream"](t,h,alt,p,X,tr&ready,test,ready,mode)
  np.testing.assert_equal(q[t<=e0],mut[t<=e0])
  arms[k+"_"+mode]=q
out={}
for yr in (2020,2021):
 sel=test&ready&(t.astype("datetime64[s]").astype("datetime64[Y]")==np.datetime64(str(yr),"Y"))
 yy=y[sel];ref=(p[sel]>thr[sel])==yy
 months=t[sel].astype("datetime64[s]").astype("datetime64[M]")
 M=np.array([months==k for k in np.unique(months)],int)
 I=np.random.default_rng(20261216).integers(len(M),size=(4000,len(M)))
 f=lambda x:(M@x)[I].sum(1)
 gg={}
 for k,u in arms.items():
  g=(u[sel]>thr[sel])==yy;delta=g.astype(int)-ref
  ci=50*(f(delta*yy)/f(yy)+f(delta*~yy)/f(~yy)); L=50*(f(g*yy)/f(yy)+f(g*~yy)/f(~yy))
  gg[k]=dict(ba=float(50*(g[yy].mean()+g[~yy].mean())),brier=float(((u[sel]-yy)**2).mean()),repair=int((delta==1).sum()),harm=int((delta==-1).sum()),delta_ci=np.quantile(ci,[.025,.975]).tolist(),lower_abs=float(np.quantile(L,.05)))
 out[yr]=dict(n=int(sel.sum()),scores=gg)
print(json.dumps(out,indent=2))
