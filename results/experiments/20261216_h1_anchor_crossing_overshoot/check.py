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
assert h==3600 and np.all(t%h==0)
hours=t[:,None]-h-np.arange(48,0,-1)[None,:]*h
j,v=B["exact"](c,hours)
seg=a[j]
oc=seg[:,:,[1,2,3]]
ready=ok&v.all(1)&np.isfinite(oc).all((1,2))&(oc>0).all((1,2))
assert np.all(hours[:,-1]==t-2*h)
assert np.all(hours[ready,0]==t[ready]-49*h)
anc=np.median(oc[:,:24,2],axis=1)
span=np.median(oc[:,:24,0]-oc[:,:24,1],axis=1)
ready&=span>0
seq=oc[:,24:,2]-anc[:,None]
def gram(seq,scale):
 p0=seq[:,:-1];p1=seq[:,1:]
 cross=((p0<0)&(p1>0))|((p0>0)&(p1<0))
 wide=cross&(np.minimum(np.abs(p0),np.abs(p1))>=scale[:,None]/4)
 loc=np.arange(p0.shape[1])[None,:]
 last=np.maximum(0,np.where(wide,loc,-1).max(1))
 first=np.minimum(p0.shape[1]-1,np.where(wide,loc,p0.shape[1]).min(1))
 coarse=cross.any(1).astype(int)+wide.any(1).astype(int)
 code=lambda z:np.where(wide.any(1),2+(p1[np.arange(len(seq)),z]>0),cross.any(1))
 return coarse,code(last),code(first)
np.testing.assert_equal(gram(np.array([[-2,2,-3]]),np.ones(1)),([2],[2],[3]))
coarse,z,rev=gram(seq,span)
side=(p>thr).astype(int)
features={"cross":np.eye(4)[2*side+(coarse>0)],
          "wide":np.eye(6)[3*side+coarse],
          "ordered":np.eye(8)[4*side+z],
          "reverse":np.eye(8)[4*side+rev]}
r=y.astype(float)-p
e0=int(np.datetime64("2021-01-01","s").astype("int64"))
alt=np.where(t>=e0,1-y,y).astype(float)-p
arms={"cut":p}
for k,X in features.items():
 for mode in (("frozen","expand") if k=="ordered" else ("expand",)):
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
 out[yr]=dict(n=int(sel.sum()),cross=int((coarse[sel]>0).sum()),wide=int((coarse[sel]==2).sum()),reversed_order_changes=int((z[sel]!=rev[sel]).sum()),order_decision_changes=int(((arms['ordered_expand'][sel]>thr[sel])!=(arms['wide_expand'][sel]>thr[sel])).sum()),reverse_decision_changes=int(((arms['ordered_expand'][sel]>thr[sel])!=(arms['reverse_expand'][sel]>thr[sel])).sum()),scores=gg)
print(json.dumps(out,indent=2))
