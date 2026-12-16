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
hours=t[:,None]-h-np.arange(24,-1,-1)*3600
ij,hv=B["exact"](c,hours)
ik,hw=B["exact"](c,hours-7*h)
ready=hv.all(1)&hw.all(1)&valid
fit=tr&ready
assert (c[ij[ready]]<=t[ready,None]-h).all()
assert (c[ik[ready]]<=t[ready,None]-8*h).all()
def rv(idx):
 return np.maximum(.001,np.sqrt((np.diff(np.log(a[idx,3]),axis=1)**2).sum(1)))
now=rv(ij)
lag=rv(ik)
cuts=np.quantile(amp[fit],[.25,.5,.75])
clim=np.quantile(now[fit],[1/3,2/3])
edges=np.arange(-12,12.001,.125)
mid=np.exp2((edges[:-1]+edges[1:])/2)
ii=np.flatnonzero(test&ready)
assert np.all(t[ii[:-1]]<=t[ii[1:]]-h)
def replay(A,kind):
 scale=lag if kind=="lag_online" else now
 assert np.all(scale[ready]>0)
 scale=np.where(scale>0,scale,1.)
 x=np.digitize(A,cuts)
 C=np.full((3,4),.5)
 ctx=np.digitize(scale,clim)
 np.add.at(C,(ctx[fit],x[fit]),1)
 ratio=np.maximum(A/scale,2.**-12)
 hb=np.clip(np.searchsorted(edges,np.log2(ratio),side="right")-1,0,len(mid)-1)
 hist=np.bincount(hb[fit],minlength=len(mid))
 splits=np.searchsorted(mid,cuts[None,:]/scale[:,None],side="left")
 P=np.empty((len(ii),4))
 for z,i in enumerate(ii):
  if kind=="direct":
   v=C[ctx[i]]
   P[z]=v/v.sum()
   C[ctx[i],x[i]]+=1
  else:
   cs=np.r_[0,np.cumsum(hist)]
   v=np.diff(np.r_[0,cs[splits[i]],cs[-1]])+.5
   P[z]=v/v.sum()
   if kind!="frozen":hist[hb[i]]+=1
 return P
arms={}
e0=int(np.datetime64("2021-01-01","s").astype("int64"))
mut=amp.copy()
mut[t>=e0]*=3
for key in ("direct","ratio_online","lag_online","frozen"):
 arms[key]=replay(amp,key)
 np.testing.assert_equal(arms[key][t[ii]<=e0],replay(mut,key)[t[ii]<=e0])
out={}
for yr in (2020,2021):
 sel=t[ii].astype("datetime64[s]").astype("datetime64[Y]")==np.datetime64(str(yr),"Y")
 i=ii[sel]
 ref=(p[i]>thr[i])==y[i]
 a0=np.digitize(amp[i],cuts)
 months=t[i].astype("datetime64[s]").astype("datetime64[M]")
 M=np.array([months==k for k in np.unique(months)],int)
 I=np.random.default_rng(20261216).integers(len(M),size=(4000,len(M)))
 den=M.sum(1)[I].sum(1)
 gg={}
 for key,u in arms.items():
  A=u[sel]; guess=A.argmax(1); good=(guess==a0)
  lg=-np.log(A[np.arange(len(a0)),a0])
  cmps={}
  for ck in ("direct","lag_online","frozen"):
   z=(good.astype(int)-(arms[ck][sel].argmax(1)==a0))*ref
   cmps[ck]=dict(net=int(z.sum()),ci=np.quantile(100*(M@z)[I].sum(1)/den,[.025,.975]).tolist())
  gg[key]=dict(exact_pct=float(100*(good&ref).mean()),balanced_amp_pct=float(100*np.mean([good[a0==k].mean() for k in range(4)])),amp_logloss=float(lg.mean()),predicted_bin_counts=np.bincount(guess,minlength=4).tolist(),n_right=int((good&ref).sum()),comparisons=cmps)
 out[yr]=dict(n=len(i),twin_ba_pct=float(50*(ref[y[i]].mean()+ref[~y[i]].mean())),arms=gg)
print(json.dumps(out,indent=2))
