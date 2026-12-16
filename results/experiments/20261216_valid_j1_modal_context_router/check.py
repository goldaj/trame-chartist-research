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
j,v=B["exact"](t,t[:,None]-np.arange(1,9)*h)
ready=(v&valid[j]).all(1)&valid
assert np.all(t[j[ready]]<=t[ready,None]-h)
diss=test&ready&((run//3)!=ref)
fit_idx=np.flatnonzero(diss&(t<e0))
run_idx=np.flatnonzero(diss&(t>=e0))
assert t[fit_idx].max()<=t[run_idx].min()-h and np.all(t[run_idx[:-1]]<=t[run_idx[1:]]-h)
A=np.maximum(amp[j[:,0]],1e-6);M0=np.maximum(np.median(amp[j[:,1:]],1),1e-6)
X0=np.c_[np.log(np.maximum(ratio,1.)),np.log(A/M0),y[j[:,0]]==ref]
good=y!=ref
def logistic(X,s,targ):
 C=np.zeros(X.shape[1]);L=np.diag([0]+[1]*(X.shape[1]-1));Z=X[s];yy=targ[s]
 for _ in range(25):
  p0=1/(1+np.exp(np.clip(-Z@C,-50,50)));v=np.maximum(p0*(1-p0),1e-9)
  delta=np.linalg.solve((Z.T*v)@Z+L,Z.T@(yy-p0)-L@C);C+=delta
  if np.linalg.norm(delta)<1e-9:break
 return C
def stream(k,online,target):
 X=X0[:,:k]
 if k:
  mu=X[fit_idx].mean(0);sd=X[fit_idx].std(0)
  X=(X-mu)/np.maximum(sd,1e-9)
 X=np.c_[np.ones(len(X)),X]
 B0=logistic(X,fit_idx,target)
 P=[]
 for z,j0 in enumerate(run_idx):
  b=B0 if not online or z==0 else logistic(X,np.r_[fit_idx,run_idx[:z]],target)
  P.append(1/(1+np.exp(np.clip(-X[j0]@b,-50,50))))
 return np.array(P)
select=test&ready&(t>=e0)
ix=np.searchsorted(t[select],t[run_idx])
np.testing.assert_equal(t[select][ix],t[run_idx])
month=t[select].astype("datetime64[s]").astype("datetime64[M]")
M=np.array([month==z for z in np.unique(month)],int)
I=np.random.default_rng(20261216).integers(len(M),size=(4000,len(M)))
f=lambda v:(M@v)[I].sum(1)
yy=y[select];r=ref[select]==yy;py=good[run_idx]
def auc(a0,good0):
 a=a0[good0];b=a0[~good0];return float((a[:,None]>b).sum()+.5*(a[:,None]==b).sum()),len(a)*len(b)
strata=month[ix].astype(int)*2+ref[run_idx]
report={}
for k,on in [(0,False),(1,False),(1,True),(3,False),(3,True)]:
 pp=stream(k,on,good)
 ghost=t>=int(np.datetime64("2021-07-01","s").astype("int64"))
 np.testing.assert_equal(pp[t[run_idx]<=t[ghost].min()],stream(k,on,good^ghost)[t[run_idx]<=t[ghost].min()])
 fire=pp>.5;chg=np.zeros(len(r),bool);chg[ix[fire]]=True
 final=r^chg;delta=final.astype(int)-r
 ci=50*(f(delta*yy)/f(yy)+f(delta*~yy)/f(~yy))
 v,w=auc(pp,py)
 pairs=np.asarray([auc(pp[strata==z],py[strata==z]) for z in np.unique(strata)]).sum(0)
 report[f"features{k}_online{int(on)}"]=dict(ba=float(50*(final[yy].mean()+final[~yy].mean())),brier=float(((pp-py)**2).mean()),repair=int((fire&py).sum()),harm=int((fire&~py).sum()),auc=v/w,strata_auc=float(pairs[0]/pairs[1]),delta_ci=np.quantile(ci,[.025,.975]).tolist())
print(json.dumps(dict(fit=len(fit_idx),test_dissents=len(run_idx),test_n=len(r),TWIN=float(50*(r[yy].mean()+r[~yy].mean())),scores=report),indent=2))
