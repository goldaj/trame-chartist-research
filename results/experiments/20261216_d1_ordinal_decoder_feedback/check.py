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
x=np.digitize(amp,cuts)
ctx=np.digitize(now,clim)
C=np.full((3,4),.5)
np.add.at(C,(ctx[fit],x[fit]),1)
direct=(C/C.sum(1,keepdims=True))[ctx[ii]]
F=np.bincount(x[fit],minlength=4)+.5
flat=np.repeat((F/F.sum())[None,:],len(ii),axis=0)
def ratio(scale):
 hb=np.clip(np.searchsorted(edges,np.log2(np.maximum(amp/scale,2.**-12)),side="right")-1,0,len(mid)-1)
 cnt=np.r_[0,np.cumsum(np.bincount(hb[fit],minlength=len(mid)))]
 spl=np.searchsorted(mid,cuts[None,:]/scale[ii,None],side="left")
 v=np.diff(np.c_[np.zeros(len(ii)),cnt[spl],np.full(len(ii),cnt[-1])],axis=1)+.5
 return v/v.sum(1,keepdims=True)
P=np.stack([direct,ratio(now),ratio(lag),flat],axis=1)
assert np.allclose(P.sum(2),1)
def mix(y0):
 score=np.zeros(4)
 Q=[]; W=[]
 for z in range(len(ii)):
  v=np.exp(score-score.max());w=v/v.sum()
  Q.append(w@P[z]);W.append(w)
  score=.97*score+np.log(P[z,:,y0[z]])
 return np.array(Q),np.array(W)
a0=x[ii]
Q,W=mix(a0)
e0=int(np.datetime64("2021-01-01","s").astype("int64"))
np.testing.assert_equal(Q[t[ii]<=e0],mix(np.where(t[ii]>=e0,(a0+1)%4,a0))[0][t[ii]<=e0])
arms={"online":Q,"equal":P.mean(1),"direct":direct,"flat":flat,"ratio":P[:,1,:],"lag_ratio":P[:,2,:]}
out={}
for yr,expected in [(2020,[58,55]),(2021,[66,66])]:
 sel=t[ii].astype("datetime64[s]").astype("datetime64[Y]")==np.datetime64(str(yr),"Y")
 i=ii[sel];yy=a0[sel];ref=(p[i]>thr[i])==y[i]
 months=t[i].astype("datetime64[s]").astype("datetime64[M]")
 M=np.array([months==k for k in np.unique(months)],int)
 I=np.random.default_rng(20261216).integers(len(M),size=(4000,len(M)))
 den=M.sum(1)[I].sum(1)
 gg={}
 for j,k in enumerate(("online","equal")):
  A=arms[k][sel]
  mode=A.argmax(1);md=(A.cumsum(1)>=.5).argmax(1)
  row={}
  for b,z in (("mode",mode),("median",md)):
   d=np.abs(z-yy)
   row[b]=dict(token=int((ref&(d==0)).sum()),amplitude=int((d==0).sum()),mae=float(d.mean()),wrong_two=int((d>=2).sum()))
  assert row["mode"]["token"]==expected[j]
  fixed=lambda u:np.quantile((M@u)[I].sum(1)/den,[.025,.975]).tolist()
  gg[k]=dict(changes=int((mode!=md).sum()),rows=row,interval_distance_delta=fixed(abs(md-yy)-abs(mode-yy)),interval_token_delta=fixed(100*ref*((md==yy).astype(int)-(mode==yy))))
 out[yr]=dict(n=len(i),arms=gg)
print(json.dumps(out,indent=2))
