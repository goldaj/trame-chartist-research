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
edges=np.quantile(amp[tr&valid],[1/3,2/3])
amps=np.digitize(amp,edges)
c0=p*(1-thr);c1=(1-p)*thr
u=np.divide(c0,c0+c1,out=np.full_like(c0,.5),where=(c0+c1)>0)
ref=p>thr
np.testing.assert_equal(u>.5,ref)
def contexts(Y,A):
 idx,exists=B["exact"](t,t-h)
 out=np.where(exists&valid[idx],3*Y[idx]+A[idx],-1)
 assert np.all(t[idx[out>=0]]<=t[out>=0]-h)
 return out
def replay(Y,A,condition,update):
 ctx=contexts(Y,A)
 cnt=np.ones((7,2,3))
 fit=np.flatnonzero(tr&valid)
 np.add.at(cnt,(np.zeros(len(fit),int),Y[fit].astype(int),A[fit]),1)
 good=fit[ctx[fit]>=0]
 np.add.at(cnt,(1+ctx[good],Y[good].astype(int),A[good]),1)
 out=np.full(len(t),-1);ratio=np.ones(len(t))
 q=np.flatnonzero(test)
 for i,k in enumerate(q):
  if update and i:
   j=q[i-1]
   if valid[j]:
    assert t[j]<=t[k]-h
    cnt[0,int(Y[j]),A[j]]+=1
    if ctx[j]>=0:cnt[1+ctx[j],int(Y[j]),A[j]]+=1
  A0=cnt[1+ctx[k]] if condition and ctx[k]>=0 else cnt[0]
  P=A0/A0.sum(1,keepdims=True)*np.array([1-u[k],u[k]])[:,None]
  np.testing.assert_allclose(P.sum(1),[1-u[k],u[k]],atol=1e-14)
  im=P.argmax(1); pk=P[[0,1],im]
  side=(bool(pk[1]>pk[0]) if pk[0]!=pk[1] else ref[k]) if ctx[k]>=0 else ref[k]
  out[k]=3*side+im[int(side)]
  if side!=ref[k]:ratio[k]=pk[int(side)]/max(pk[int(ref[k])],1e-300)
 return out,ratio
run,ratio=replay(y,amps,True,True)
e0=int(np.datetime64("2021-01-01","s").astype("int64"))
ys=y^(t>=e0)
rr,r0=replay(ys,amps,True,True)
np.testing.assert_equal(run[t<=e0],rr[t<=e0])
np.testing.assert_equal(ratio[t<=e0],r0[t<=e0])
margin=np.abs(p-thr); half=margin<np.median(margin[tr])
def wins(g,sc):
 a=sc[g];b=sc[~g]
 return float((a[:,None]>b).sum()+.5*(a[:,None]==b).sum())
rng=np.random.default_rng(20261216)
out={}
for yr,e in [(2020,38),(2021,34)]:
 sel=test&(t.astype("datetime64[s]").astype("datetime64[Y]")==np.datetime64(str(yr),"Y"))&((run//3)!=ref)
 good=ref[sel]!=y[sel]
 assert good.sum()==e
 ss=t[sel].astype("datetime64[s]").astype("datetime64[M]").astype(int)*2+ref[sel]
 groups=[np.flatnonzero(ss==z) for z in np.unique(ss)]
 denom=sum(int(good[z].sum()*(~good[z]).sum()) for z in groups)
 perms=[rng.random((4000,len(z))).argsort(1) for z in groups]
 rows={}
 for k,s in {"ratio":ratio[sel],"margin":-margin[sel]}.items():
  z0=sum(wins(good[z],s[z]) for z in groups)
  sim=np.zeros(4000)
  for z,perm in zip(groups,perms,strict=True):
   a=s[z]
   ranks=(a[:,None]>a).sum(1)+.5*(a[:,None]==a).sum(1)+.5
   nh=int(good[z].sum())
   sim+=ranks[perm[:,:nh]].sum(1)-nh*(nh+1)*.5
   assert abs(ranks[good[z]].sum()-nh*(nh+1)*.5-wins(good[z],a))<1e-8
  rows[k]=dict(auc=wins(good,s)/(good.sum()*(~good).sum()),strata_auc=z0/denom,null_pct=float(100*(sim>=z0).mean()),equal_pairs=int((s[good,None]==s[~good]).sum()))
 out[yr]=dict(correct=int(good.sum()),wrong=int((~good).sum()),strata_pairs=denom,total_pairs=int(good.sum()*(~good).sum()),scores=rows)
print(json.dumps(out,indent=2))
