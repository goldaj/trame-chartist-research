from pathlib import Path
from hashlib import sha1,sha256
import json,numpy as np,sys
loader,panel=sys.argv[1:]
b=Path(loader).read_bytes()
assert sha1(f"blob {len(b)}\0".encode()+b).hexdigest()=="10c6180e85ec6d893f128f902da9568d4825835b"
B={"__name__":"__frozen__"};exec(b,B)
raw=Path(panel).read_bytes()
assert sha256(raw).hexdigest()=="7d7e3799bfa48c280f6c6a40e2eea91379c4c8cfd5068bbccca5109ca6609a4e"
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
 hold=ready&(o>=ep("2021-10-01"))&(o<ep("2021-12-01"))&(t<end)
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
 mon=O.astype("datetime64[s]").astype("datetime64[M]")
 day=(O-mon.astype("datetime64[s]").astype("int64"))//(24*H)
 grp=mon.astype("int64")*5+day//7
 Q=np.array([grp==k for k in np.unique(grp)],int)
 labels=np.unique(grp)//5
 rng=np.random.default_rng(20261216)
 pieces=[np.flatnonzero(labels==mm) for mm in np.unique(labels)]
 I=np.concatenate([g[rng.integers(len(g),size=(4000,len(g)))] for g in pieces],axis=1)
 f=lambda x:(Q@x)[I].sum(1)
 ww=np.where(u,50./u.sum(),50./(~u).sum())
 scores={}; goods={}
 den1=f(u);den0=f(~u);keep=(den1>0)&(den0>0)
 for k,q in preds.items():
  g=(q>thr[hold])==u
  delta=g.astype(int)-b
  ci=50*(f(delta*u)[keep]/den1[keep]+f(delta*~u)[keep]/den0[keep])
  scores[k]=dict(pred_up=int((q>thr[hold]).sum()),ba=float(ww@g),brier=float(((q-u)**2).mean()),repair=int((delta==1).sum()),harm=int((delta==-1).sum()),delta_ci=np.quantile(ci,[.025,.975]).tolist(),oracle=float(ww@(b|g)))
  goods[k]=g
 assert n==85 and int(hold.sum())==56
 assert abs(scores["fusion"]["brier"]-0.24885814205485282)<1e-12
 assert scores["fusion"]["pred_up"]==0 and scores["base"]["pred_up"]==30
 k=goods["fusion"]&~b&~goods["spot"]&~goods["delayed"]
 out[which]=dict(train=n,test=int(hold.sum()),blocks=len(Q),truth_up=int(u.sum()),months={str(m):int((mon==m).sum()) for m in np.unique(mon)},scores=scores,fusion_unique=int(k.sum()),fusion_unique_pts=float(ww@k))
print(json.dumps(out,indent=2,allow_nan=False))
