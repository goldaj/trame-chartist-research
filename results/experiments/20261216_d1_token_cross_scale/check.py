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
cuts=np.quantile(amp[fit],[.25,.5,.75])
mag24=np.median(amp[j],axis=1)
clim=np.quantile(mag24[fit],[1/3,2/3])
wd=((t-h)//h+3)%7
tod=np.where(wd<3,0,np.where(wd<5,1,2))
rv=np.maximum(.001,np.sqrt(sq.sum(1)))
rvcut=np.quantile(rv[fit],[1/3,2/3])
rv0=np.digitize(rv,rvcut)
def replay(A,k,online):
 C=np.ones((3,4),int)
 x=np.digitize(A,cuts)
 scale=np.digitize(np.median(A[j],axis=1),clim)
 context={"scale":scale,"flat":np.zeros(len(t),int),"weekday":tod,"rv":rv0}[k]
 np.add.at(C,(context[fit],x[fit]),1)
 P=np.zeros((len(t),4))
 ii=np.flatnonzero(test&ready)
 for z,i in enumerate(ii):
  c=context[i]
  P[i]=C[c]/C[c].sum()
  if online:
   if z+1<len(ii):assert t[i]<=t[ii[z+1]]-h
   C[c,x[i]]+=1
 return P
mut=amp.copy()
e0=int(np.datetime64("2021-01-01","s").astype("int64"))
mut[t>=e0]*=3
arms={}
for k in ("scale","flat","weekday","rv"):
 for online in (False,True):
  s=k+("_online" if online else "_frozen")
  P=replay(amp,k,online)
  np.testing.assert_equal(P[t<=e0],replay(mut,k,online)[t<=e0])
  arms[s]=P
out={}
for yr in (2020,2021):
 sel=test&ready&(t.astype("datetime64[s]").astype("datetime64[Y]")==np.datetime64(str(yr),"Y"))
 ref=(p[sel]>thr[sel])==y[sel]
 a0=np.digitize(amp[sel],cuts)
 months=t[sel].astype("datetime64[s]").astype("datetime64[M]")
 M=np.array([months==k for k in np.unique(months)],int)
 I=np.random.default_rng(20261216).integers(len(M),size=(4000,len(M)))
 den=M.sum(1)[I].sum(1)
 gg={}
 for k,u in arms.items():
  A=u[sel];good=(A.argmax(1)==a0)
  lg=-np.log(A[np.arange(len(a0)),a0])
  cmp="flat_"+k.split("_")[-1]
  L=arms[cmp][sel]
  q=(good.astype(int)-(L.argmax(1)==a0))*ref
  gg[k]=dict(exact_pct=float(100*(good&ref).mean()),amp_pct=float(100*good.mean()),amp_logloss=float(lg.mean()),delta_ci_exact=np.quantile(100*(M@q)[I].sum(1)/den,[.025,.975]).tolist(),predicted_bin_counts=np.bincount(A.argmax(1),minlength=4).tolist(),n_right=int((good&ref).sum()))
 out[yr]=dict(n=int(sel.sum()),scale_online_decision_changes=int((arms["scale_online"][sel].argmax(1)!=arms["scale_frozen"][sel].argmax(1)).sum()),twin_ba_pct=float(50*(ref[y[sel]].mean()+ref[~y[sel]].mean())),arms=gg)
print(json.dumps(out,indent=2))
