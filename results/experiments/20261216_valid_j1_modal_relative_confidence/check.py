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
out={}
for yr,e in [(2020,38),(2021,34)]:
 sel=test&(t.astype("datetime64[s]").astype("datetime64[Y]")==np.datetime64(str(yr),"Y"))
 yy=y[sel];ref_ok=ref[sel]==yy
 diff=(run[sel]//3)!=ref[sel];assert int((diff&~ref_ok).sum())==e
 days=t[sel].astype("datetime64[s]").astype("datetime64[M]")
 M=np.array([days==z for z in np.unique(days)],int)
 I=np.random.default_rng(20261216).integers(len(M),size=(4000,len(M)))
 f=lambda a:(M@a)[I].sum(1)
 rows={}
 for k,m in (("all",np.ones(len(yy),bool)),("low_half",half[sel])):
  for lim in (1.,1.10,1.25,1.50):
   g=m&diff&(ratio[sel]>=lim);ok=ref_ok^g;delta=ok.astype(int)-ref_ok
   ci=50*(f(delta*yy)/f(yy)+f(delta*~yy)/f(~yy));abs_=50*(f(ok*yy)/f(yy)+f(ok*~yy)/f(~yy))
   rows[k+"_"+str(lim)]=dict(n=int(g.sum()),repairs=int((g&~ref_ok).sum()),harms=int((g&ref_ok).sum()),ba=float(50*(ok[yy].mean()+ok[~yy].mean())),delta_ci=np.quantile(ci,[.025,.975]).tolist(),lower_absolute=float(np.quantile(abs_,.05)))
 out[yr]=dict(TWIN=float(50*(ref_ok[yy].mean()+ref_ok[~yy].mean())),scores=rows)
print(json.dumps(out,indent=2))
