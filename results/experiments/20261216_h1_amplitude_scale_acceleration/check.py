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
assert h==3600
J,V=B["exact"](t,t[:,None]-np.arange(72,0,-1)*h)
ready=(V&valid[J]).all(1)&valid
fit=tr&ready
assert (t[J[ready]]<=t[ready,None]-h).all()
cuts=np.quantile(amp[fit],[.25,.5,.75])
edges=np.arange(-12,12.001,.125)
mid=np.exp2((edges[:-1]+edges[1:])/2)
ii=np.flatnonzero(test&ready)
assert np.all(t[ii[:-1]]<=t[ii[1:]]-h)
def replay(A,kind,online):
 med=np.median(A[J].reshape(len(t),3,24),axis=2)
 assert np.all(med[ready]>0)
 med=np.maximum(med,1e-12)
 scale=med[:,2]
 # Indexed from oldest to newest; only the regime is delayed, not the output scale.
 reg={"actual":np.digitize(med[:,2]/med[:,1],[2/3,1.5]),"lag":np.digitize(med[:,1]/med[:,0],[2/3,1.5]),"base":np.zeros(len(t),int)}[kind]
 hb=np.clip(np.searchsorted(edges,np.log2(np.maximum(A/scale,2.**-12)),side="right")-1,0,len(mid)-1)
 cnt=np.zeros((3,len(mid)),int);np.add.at(cnt,(reg[fit],hb[fit]),1)
 splits=np.searchsorted(mid,cuts[None,:]/scale[:,None],side="left")
 P=np.empty((len(ii),4))
 for z,i in enumerate(ii):
  r=reg[i];C=np.r_[0,cnt[r].cumsum()]
  f=np.diff(np.r_[0,C[splits[i]],C[-1]])+.5
  P[z]=f/f.sum()
  if online:cnt[r,hb[i]]+=1
 return P,reg[ii]
mut=amp.copy()
e0=int(np.datetime64("2021-01-01","s").astype("int64"))
mut[t>=e0]*=3
arms={}
for k,m,o in [("actual","actual",True),("lag","lag",True),("base","base",True),("frozen","actual",False)]:
 arms[k],r=replay(amp,m,o)
 np.testing.assert_equal(arms[k][t[ii]<=e0],replay(mut,m,o)[0][t[ii]<=e0])
 if k=="actual":reg=r
out={}
for yr in (2020,2021):
 sel=t[ii].astype("datetime64[s]").astype("datetime64[Y]")==np.datetime64(str(yr),"Y")
 i=ii[sel];ref=(p[i]>thr[i])==y[i]
 yy=np.digitize(amp[i],cuts);n=len(i)
 months=t[i].astype("datetime64[s]").astype("datetime64[M]")
 M=np.array([months==k for k in np.unique(months)],int)
 I=np.random.default_rng(20261216).integers(len(M),size=(4000,len(M)))
 den=M.sum(1)[I].sum(1)
 gg={}
 comp=arms["base"][sel].argmax(1)==yy
 for k,u in arms.items():
  A=u[sel]; guess=A.argmax(1); good=(guess==yy);lg=-np.log(A[np.arange(n),yy]);d=(good.astype(int)-comp)*ref
  gg[k]=dict(right=int((good&ref).sum()),amp_accuracy=float(good.mean()),amp_logloss=float(lg.mean()),ranked_brier=float(((A.cumsum(1)[:,:3]-(yy[:,None]<=np.arange(3)))**2).mean()),token_delta_ci=np.quantile(100*(M@d)[I].sum(1)/den,[.025,.975]).tolist(),changes=int((guess!=arms["base"][sel].argmax(1)).sum()))
 out[yr]=dict(n=n,regime_counts=np.bincount(reg[sel],minlength=3).tolist(),arms=gg)
print(json.dumps(out,indent=2))
