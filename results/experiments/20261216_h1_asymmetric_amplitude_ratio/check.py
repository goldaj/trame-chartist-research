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
j,v=B["exact"](t,t[:,None]-np.arange(24,0,-1)*h)
k,w=B["exact"](t,t[:,None]-(168+np.arange(24,0,-1))*h)
ready=(v&valid[j]).all(1)&(w&valid[k]).all(1)&valid
fit=tr&ready
assert (t[j[ready]]<=t[ready,None]-h).all()
assert (t[k[ready]]<=t[ready,None]-169*h).all()
cuts=np.quantile(amp[fit],[.25,.5,.75])
clim=np.quantile(np.median(amp[j[fit]],axis=1),[1/3,2/3])
edges=np.arange(-12,12.001,.125)
mid=np.exp2((edges[:-1]+edges[1:])/2)
ii=np.flatnonzero(test&ready)
assert np.all(t[ii[:-1]]<=t[ii[1:]]-h)
scale=np.median(amp[j],axis=1)
assert np.all(scale[ready]>0)
scale=np.where(scale>0,scale,1.)
x=np.digitize(amp,cuts)
h_bin=np.clip(np.searchsorted(edges,np.log2(np.maximum(amp/scale,2.**-12)),side="right")-1,0,len(mid)-1)
splits=np.searchsorted(mid,cuts[None,:]/scale[:,None],side="left")
su=p*(1-thr);sd=(1-p)*thr
u=np.divide(su,su+sd,out=np.full_like(su,.5),where=(su+sd)>0)
ref=p>thr
np.testing.assert_equal(ref,u>.5)
def replay(Y,side_mode,update):
 group=Y[j[:,-1]] if side_mode=="lag" else Y
 H=np.zeros((2,len(mid)),int)
 if side_mode=="shared":H[:]=np.bincount(h_bin[fit],minlength=len(mid))
 else:np.add.at(H,(group[fit].astype(int),h_bin[fit]),1)
 P=np.empty((len(ii),2,4))
 for z,i in enumerate(ii):
  C=np.c_[np.zeros(2,dtype=int),H.cumsum(1)]
  v=np.diff(np.c_[np.zeros(2),C[:,splits[i]],C[:,-1]],axis=1)+.5
  P[z]=v/v.sum(1,keepdims=True)
  if update:
   if side_mode=="shared":H[:,h_bin[i]]+=1
   else:H[int(group[i]),h_bin[i]]+=1
 return P
P={}
t0=int(np.datetime64("2021-01-01","s").astype("int64"))
for key,mode,upd in [("shared","shared",True),("frozen","sign",False),("actual","sign",True),("lag","lag",True)]:
 P[key]=replay(y,mode,upd)
 np.testing.assert_equal(P[key][t[ii]<=t0],replay(y^(t>=t0),mode,upd)[t[ii]<=t0])
out={}
for yr,e in [(2020,8689),(2021,8760)]:
 sel=t[ii].astype("datetime64[s]").astype("datetime64[Y]")==np.datetime64(str(yr),"Y")
 i=ii[sel];assert len(i)==e
 j0=np.arange(len(i))
 yy=y[i].astype(int)
 rr=ref[i].astype(int)
 truth=x[i]
 signs=np.c_[1-u[i],u[i]]
 months=t[i].astype("datetime64[s]").astype("datetime64[M]")
 M=np.array([months==k for k in np.unique(months)],int)
 I=np.random.default_rng(20261216).integers(len(M),size=(4000,len(M)))
 dn=M.sum(1)[I].sum(1)
 gs={};base=P["shared"][sel][j0,rr].argmax(1)
 for key,D in P.items():
  A=D[sel];A0=np.einsum("ni,nik->nk",signs,A);g=A[j0,rr].argmax(1)
  exact=(g==truth)&(rr==yy)
  d=(exact.astype(int)-((base==truth)&(rr==yy)))
  score=A[j0,yy,truth]*signs[j0,yy]
  gs[key]=dict(right=int(exact.sum()),joint_logloss=float(-np.log(np.clip(score,1e-12,1)).mean()),
     amp_logloss=float(-np.log(A0[j0,truth]).mean()),tails=[float(((A0[:,q]-(truth==q))**2).mean()) for q in (0,3)],
     delta_ci=np.quantile(100*(M@d)[I].sum(1)/dn,[.025,.975]).tolist(),changes=int((g!=base).sum()))
 out[yr]=dict(n=len(i),arms=gs)
print(json.dumps(out,indent=2))
