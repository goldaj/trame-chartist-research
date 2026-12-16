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
oc=seg[:,:,[0,3]]
ready=ok&v.all(1)&np.isfinite(oc).all((1,2))&(oc>0).all((1,2))
assert np.all(hours[:,-1]==t-2*h)
assert np.all(hours[ready,0]==t[ready]-49*h)
log=np.log(np.where(oc>0,oc,1))
width=np.abs(log[:,:24,1]-log[:,:24,0]).sum(1)/4
ready&=width>0
q=log[:,24:,1]-log[:,24,0,None]
def symbol(q,w):
 hi=q>=w[:,None];lo=q<=-w[:,None]
 H=hi.any(1);L=lo.any(1)
 ordered=3+((hi.argmax(1)>lo.argmax(1)).astype(int))
 return np.where(H&L,ordered,H+2*L)
np.testing.assert_equal(symbol(np.array([[2,-2],[-2,2]]),np.ones(2)),[3,4])
z=symbol(q,width); rev=symbol(q[:,::-1],width)
np.testing.assert_equal(np.minimum(z,3),np.minimum(rev,3))
side=(p>thr).astype(int)
features={"unordered":np.eye(8)[4*side+np.minimum(z,3)],
          "ordered":np.eye(10)[5*side+z],
          "reverse":np.eye(10)[5*side+rev]}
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
 out[yr]=dict(n=int(sel.sum()),both=int((z[sel]>=3).sum()),reversed_order_changes=int((z[sel]!=rev[sel]).sum()),order_decision_changes=int(((arms['ordered_expand'][sel]>thr[sel])!=(arms['unordered_expand'][sel]>thr[sel])).sum()),reverse_decision_changes=int(((arms['ordered_expand'][sel]>thr[sel])!=(arms['reverse_expand'][sel]>thr[sel])).sum()),scores=gg)
print(json.dumps(out,indent=2))
