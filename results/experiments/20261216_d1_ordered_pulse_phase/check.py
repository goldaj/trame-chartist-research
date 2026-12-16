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
grid=np.arange(24)
def peaks(x):
 j0=x.argmax(1)
 masked=np.where(np.abs(grid[None,:]-j0[:,None])>=3,x,-np.inf)
 j1=masked.argmax(1)
 assert np.all(np.abs(j0-j1)>=3)
 return np.sort(np.c_[j0,j1],axis=1)
res=peaks(vol)-peaks(w)
altres=peaks(np.roll(vol,8,axis=1))-peaks(w)
sg=np.sign(res).astype(int);sg_rot=np.sign(altres).astype(int)
ss=np.sort(sg,axis=1)
tokens={"ordered":3*(sg[:,0]+1)+sg[:,1]+1,"unordered":3*(ss[:,0]+1)+ss[:,1]+1,
        "center":np.sign(res.sum(1)).astype(int)+1,"rotate":3*(sg_rot[:,0]+1)+sg_rot[:,1]+1}
for k,z in tokens.items():features[k]=np.eye(18)[9*side+z]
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
 out[yr]=dict(n=int(sel.sum()),scores=gg,zero_center=int((sel&(res.sum(1)==0)).sum()),zero_center_opposite=int((sel&(res.sum(1)==0)&(res.prod(1)<0)).sum()),opposite=int((sel&(res.prod(1)<0)).sum()),changes_vs_rotate=int((sel&(tokens["ordered"]!=tokens["rotate"])).sum()))
print(json.dumps(out,indent=2))
