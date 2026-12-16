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
hours=t[:,None]-h-np.arange(24,0,-1)[None,:]*3600+3600
j,v=B["exact"](c,hours)
ready=ok&v.all(1)&np.isfinite(a[j][:,:,[0,3]]).all((1,2))
assert np.all(hours[:,-1]==t-h)
assert np.all(hours[ready,0]==t[ready]-2*h+3600)
seg=a[j]
side=(p>thr).astype(int)
features={"side":np.eye(2)[side]}
w=np.abs(np.log(np.maximum(seg[:,:,3],1e-100)/np.maximum(seg[:,:,0],1e-100)))
vol=seg[:,:,4];ready &=np.isfinite(vol).all(1)&(vol>=0).all(1)&(vol.sum(1)>0)&(w.sum(1)>0)
signed=np.log(np.maximum(seg[:,:,3],1e-100)/np.maximum(seg[:,:,0],1e-100))
UP=signed>0;DN=signed<0;up=UP.sum(1);dn=DN.sum(1)
ready &= (up>0)&(dn>0)
sq=signed**2
def ratio(a,b):return (a-b)/np.maximum(a+b,1e-100)
def ener(z,per_event):
 pu=(z*UP).sum(1);nd=(z*DN).sum(1)
 if per_event:pu=pu/np.maximum(up,1);nd=nd/np.maximum(dn,1)
 return ratio(pu,nd)
raw={"per_event":ener(sq,True),"frequency":ratio(up,dn),"total":ener(sq,False),"rotate":ener(np.roll(sq,8,axis=1),True)}
tokens={}
for k,x in raw.items():
 assert np.max(np.abs(x[ready]))<=1.00000000001
 z=np.digitize(x,[-.25,.25])
 tokens[k]=z
 features[k]=np.eye(6)[3*side+z]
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
 out[yr]=dict(n=int(sel.sum()),scores=gg,changes_vs_total=int((sel&(tokens["per_event"]!=tokens["total"])).sum()),changes_vs_frequency=int((sel&(tokens["per_event"]!=tokens["frequency"])).sum()))
print(json.dumps(out,indent=2))
