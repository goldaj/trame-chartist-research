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
hours=t[:,None]-h-np.arange(5,0,-1)[None,:]*h
j,v=B["exact"](c,hours)
oc=a[j][:,:,[0,3]]
feat_ready=v.all(1)&np.isfinite(oc).all((1,2))&(oc>0).all((1,2))
r0=np.sign(oc[:,:,1]-oc[:,:,0])
feat_ready &= (r0!=0).all(1)
same=(r0[:,1:]==r0[:,:-1]).sum(1)
phase=np.where(same<=1,0,np.where(same>=3,2,1))
def age(ph,status,stamp):
 out=np.ones(len(ph),int)
 for i in range(1,len(ph)):
  if status[i] and status[i-1] and stamp[i]-stamp[i-1]==h and ph[i]==ph[i-1]:
   out[i]=min(4,out[i-1]+1)
 return out
np.testing.assert_equal(age([0,0,0,0,1,1],[True,True,False,True,True,True],h*np.arange(6)),[1,2,1,1,1,2])
ag=age(phase,feat_ready,t)
at=np.digitize(ag,[2,4])
lag,available=B["exact"](t,t-24*h)
ready=ok&feat_ready&available&feat_ready[lag]
assert np.all(hours[:,-1]==t-2*h) and np.all(t[lag[ready]]==t[ready]-24*h)
side=(p>thr).astype(int)
features={"side":np.eye(2)[side],"phase":np.eye(6)[3*side+phase],
          "ordered":np.eye(18)[9*side+3*phase+at],
          "delayed":np.eye(18)[9*side+3*phase+at[lag]]}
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
 out[yr]=dict(n=int(sel.sum()),phase_counts=np.bincount(phase[sel],minlength=3).tolist(),age_counts=np.bincount(at[sel],minlength=3).tolist(),age_delay_changes=int((at[sel]!=at[lag[sel]]).sum()),age_decision_changes=int(((arms["ordered_expand"][sel]>thr[sel])!=(arms["phase_expand"][sel]>thr[sel])).sum()),scores=gg)
print(json.dumps(out,indent=2))
