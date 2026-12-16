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
oc=seg[:,:,[0,3]]
ready &= (oc>0).all((1,2))
r0=np.log(np.maximum(oc[:,:,1],1e-100)/np.maximum(oc[:,:,0],1e-100))
ready &= (np.abs(r0).sum(1)>0)
def token(a):
 return np.digitize(a.sum(1)/np.maximum(np.abs(a).sum(1),1e-100),[-.1,.1])
def survives(a, groups):
 z=token(a)
 return (z!=1)&np.column_stack([token(a[:,~i])==z for i in groups]).all(1)
contig=[np.arange(24)//6==i for i in range(4)]
scattered=[np.arange(24)%4==i for i in range(4)]
ex=np.array([[3]*6+[-.1]*18,[3,-.1,-.1,-.1]*6])
np.testing.assert_equal(token(ex),[2,2])
np.testing.assert_equal(survives(ex,contig),[False,True])
z=token(r0);b0=survives(r0,contig);b1=survives(r0,scattered)
features={"imbalance":np.eye(6)[3*side+z],
          "contiguous":np.eye(12)[6*side+2*z+b0],
          "staggered":np.eye(12)[6*side+2*z+b1]}
r=y.astype(float)-p
e0=int(np.datetime64("2021-01-01","s").astype("int64"))
alt=np.where(t>=e0,1-y,y).astype(float)-p
arms={"twin":p}
for k,X in features.items():
 for mode in (("frozen","expand") if k=="contiguous" else ("expand",)):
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
 out[yr]=dict(n=int(sel.sum()),scores=gg,contiguous_robust=int((sel&b0).sum()),staggered_robust=int((sel&b1).sum()),token_disagreement=int((sel&(b0!=b1)).sum()),decision_disagreement=int(((arms['contiguous_expand'][sel]>thr[sel])!=(arms['staggered_expand'][sel]>thr[sel])).sum()))
print(json.dumps(out,indent=2))
