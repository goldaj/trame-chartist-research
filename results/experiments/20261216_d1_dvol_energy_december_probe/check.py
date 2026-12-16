from pathlib import Path
from hashlib import sha1,sha256
import json,numpy as np,sys
loader,panel=sys.argv[1:]
b=Path(loader).read_bytes()
assert sha1(f"blob {len(b)}\0".encode()+b).hexdigest()=="10c6180e85ec6d893f128f902da9568d4825835b"
B={"__name__":"__frozen__"};exec(b,B)
raw=Path(panel).read_bytes()
assert sha256(raw).hexdigest()=="2d838415d40ec20c429c45d9d438a79bee28ca286c3447635219c33bb51ddf81"
rows=np.array(json.loads(raw))
dt=(rows[:,0]/1000).astype("int64");dc=rows[:,4]
H=3600
ep=lambda d:int(np.datetime64(d,"s").astype("int64"))
start,end=ep("2021-04-01"),ep("2022-01-01")
assert np.all(dt%H==0) and np.all(np.diff(dt)>0) and np.all((dt>=start)&(dt+H<end))
assert np.isfinite(dc).all() and (dc>0).all()
c,a=B["read"]("H1",Path("input"),H); before=c<end;c=c[before];a=a[before]
assert sha256(c.astype("<i8").tobytes()+a.astype("<f8").tobytes()).hexdigest()==B["PIN"]
assert np.all(c%H==0)
orig=np.arange(start,end,H)
def series(extra):
    q=orig[:,None]-(2+extra+np.arange(48,-1,-1))[None,:]*H
    ix,ok=B["exact"](dt,q)
    z=np.log(dc[ix])
    qq=q+H
    bx,bok=B["exact"](c,qq)
    x=a[bx,3]
    assert np.all(q[:,-1]+H==orig-(1+extra)*H) and np.all(qq[:,-1]<orig)
    ready=ok.all(1)&bok.all(1)&np.isfinite(x).all(1)&(x>0).all(1)
    ret=np.diff(np.log(np.maximum(x,1e-100)),axis=1)
    now=np.sqrt(np.square(ret[:,24:]).sum(1));old=np.sqrt(np.square(ret[:,:24]).sum(1))
    return ready,z[:,-1],z[:,-1]-z[:,24],now,now-old
v,_,d,_,dr=series(23);w,_,D,_,_=series(47)
ready0=v&w
features={"intercept":np.empty((len(orig),0)),"spot":dr[:,None],"dvol":d[:,None],"fusion":np.c_[dr,d],"delayed":np.c_[dr,D]}
out={}
for which in ("D1",):
 t,h,y,p,thr,test,ok,tr,F,amp,valid=B["load_all"](which,c,a)
 o=t-h
 j,exists=B["exact"](orig,o)
 ready=ok&valid&exists&ready0[j]
 fit=ready&(o>=start)&(t<ep("2021-07-01"))
 hold=ready&(o>=ep("2021-12-01"))&(t<end)
 assert not np.any(fit&hold) and np.all(t[fit]<o[hold].min())
 u=y[hold]; n=int(fit.sum()); b=(p[hold]>thr[hold])==u
 preds={"base":p[hold]}
 Y2=y^hold
 for name,M in features.items():
  g=M[j];a0=g[fit];s0=a0.std(0);mu=a0.mean(0)
  X=np.c_[np.ones(len(g)),(g-mu)/np.maximum(s0,1e-10)]
  A=X[fit];I=np.eye(A.shape[1]);I[0,0]=0
  mat=A.T@A+.5*n*I
  def calc(Y,factor):
   beta=np.linalg.solve(mat,A.T@(Y[fit].astype(float)-p[fit]))
   beta[0]*=factor
   return np.clip(p[hold]+X[hold]@beta,0,1)
  for suffix,factor in [("",1),("_half",.5),("_centered",0)]:
   preds[name+suffix]=calc(y,factor);np.testing.assert_equal(preds[name+suffix],calc(Y2,factor))
  cut=thr[hold];preds[name+"_guard"]=np.where(p[hold]>cut,np.maximum(np.nextafter(cut,np.inf),preds[name]),np.minimum(cut,preds[name]))
  np.testing.assert_equal(preds[name+"_guard"]>cut,p[hold]>cut)
 O=o[hold]
 def conc(lag):
  q=o[:,None]-(lag+np.arange(25,0,-1))[None,:]*H
  idx,has=B["exact"](c,q)
  assert np.all(q<o[:,None])
  V=np.abs(np.diff(np.log(np.maximum(a[idx,3],1e-100)),axis=1))
  Q=V.sum(1)
  assert (has.all(1)&(Q>0))[fit|hold].all()
  return (V*V).sum(1)/np.maximum(Q**2,1e-100)
 real,delay=conc(0),conc(24)
 cut=np.quantile(real[fit],2/3)
 preds0=p[hold]; mix=preds["fusion_centered"]; T=thr[hold]
 masks={"base":np.zeros(len(u),bool),"unfiltered":np.ones(len(u),bool),
        "high":real[hold]>=cut,"delayed_high":delay[hold]>=cut,"low":real[hold]<cut}
 S={"carryover":O-97*H<ep("2021-12-01"),"december_only":O-97*H>=ep("2021-12-01"),"combined":np.ones(len(u),bool)}
 assert n==85 and len(u)>0
 for name,g in S.items():
  truth=u[g]
  if not len(truth):continue
  def score(x):
   q=np.where(x,mix,preds0); changed=(q>T)!=(preds0>T); correct=(q>T)==u
   return dict(eligible=int((x&g).sum()),flips=int((changed&g).sum()),repair=int((~b&correct&g).sum()),harm=int((b&~correct&g).sum()),correct=int(correct[g].sum()),ba=float(50*(correct[g][truth].mean()+correct[g][~truth].mean())) if min(truth.sum(),(~truth).sum())>=2 else None,brier=float(((q[g]-truth)**2).mean()))
  out[name]=dict(n=int(g.sum()),truth_up=int(truth.sum()),arms={k:score(x) for k,x in masks.items()})
print(json.dumps(dict(train=n,hh_edge=float(cut),results=out),indent=2,allow_nan=False))
