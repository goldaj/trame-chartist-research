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
 out=np.full(len(t),-1)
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
 return out
runs={k:replay(y,amps,ctx,up) for k,(ctx,up) in {"global_frozen":(False,False),"global_online":(False,True),"conditional_frozen":(True,False),"conditional_online":(True,True)}.items()}
aft=t>=int(np.datetime64("2021-01-01","s").astype("int64"))
ys=y.copy();ys[aft]=~ys[aft]
M=replay(ys,amps,True,True)
atfirst=np.flatnonzero(aft)[0]
np.testing.assert_array_equal(M[:atfirst+1],runs["conditional_online"][:atfirst+1])
margin=np.abs(p-thr)
edges_m=np.quantile(margin[tr],[.25,.5,.75])
band=np.digitize(margin,edges_m)
out={}
for year,expect in [(2020,38),(2021,34)]:
 ep=lambda z:int(np.datetime64(f"{z}-01-01","s").astype("int64"))
 q=test&(t>=ep(year))&(t<ep(year+1))
 Y=y[q];R=ref[q]
 vote=runs["conditional_online"][q]//3
 C=R==Y
 W=np.where(Y,50/Y.sum(),50/(~Y).sum())
 sc=lambda g:float(W@g)
 assert int(((vote==Y)&~C).sum())==expect
 def row(mask):
  changed=mask&(vote!=R)
  good=changed&~C;bad=changed&C
  r=np.sort(W[good])[::-1];k=np.searchsorted(np.cumsum(r),max(0.,60-sc(C)))
  return dict(support=int(mask.sum()),changes=int(changed.sum()),repairs=int(good.sum()),harms=int(bad.sum()),score=sc(C^changed),oracle=sc(C|good),min_perfect=None if k>=len(r) else int(k+1))
 out[year]=dict(total=len(Y),baseline=sc(C),bands={str(i+1):row(band[q]==i) for i in range(4)},half=row(band[q]<2),all=row(np.ones(len(Y),bool)))
print(json.dumps(dict(edges=edges_m.tolist(),years=out),indent=2))
