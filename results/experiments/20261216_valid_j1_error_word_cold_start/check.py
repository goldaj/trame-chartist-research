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
j,v=B["exact"](t,t[:,None]-np.arange(1,5)[None,:]*h)
ready=ok&valid&(v&ok[j]&valid[j]).all(1)
assert np.all(t[j[ready]]<=t[ready,None]-h)
side=(p>thr).astype(int)
def tokens(Y):
 err=Y!=side
 a=err[j]
 return {"side":side,"count":5*side+a.sum(1),"ordered":16*side+a@np.array([8,4,2,1]),"reverse":16*side+a@np.array([1,2,4,8])}
A0=tokens(y);e0=int(np.datetime64("2021-01-01","s").astype("int64"))
ys=y^(t>=e0);A1=tokens(ys)
cold_words=(t[j]>=int(np.datetime64("2020-01-01","s").astype("int64"))).all(1)
def pred(A,Y,model,cold):
 r=Y.astype(float)-p
 trn=np.flatnonzero(tr&ready) if not cold else np.array([],int)
 valid_update=ready&(cold_words if cold else True)
 ix=np.flatnonzero(test)
 keys=A[model]; evals=keys
 v=np.bincount(keys[trn],minlength=32)
 g=np.bincount(keys[trn],weights=r[trn],minlength=32).astype(float)
 n=len(trn);j=0;z=p.copy()
 for i,where in enumerate(ix):
  while j<i and t[ix[j]]<=t[where]-h:
   q=ix[j];j+=1
   if not valid_update[q]:continue
   v[keys[q]]+=1;g[keys[q]]+=r[q];n+=1
  if valid_update[where] and n>0:z[where]=np.clip(p[where]+.5*g[evals[where]]/(v[evals[where]]+.1*n),0,1)
 assert np.count_nonzero(z!=p)>600
 return z
arms={"twin":p}
for model in ["side","count","ordered"]:
 for cold in [False,True]:
  a=pred(A0,y,model,cold);b=pred(A1,ys,model,cold)
  np.testing.assert_equal(a[t<=e0],b[t<=e0])
  arms[model+("_cold" if cold else "_train")]=a
out={}
for yr in (2020,2021):
 sel=test&ready&(t-h>=int(np.datetime64("2020-04-01","s").astype("int64")))&(t.astype("datetime64[s]").astype("datetime64[Y]")==np.datetime64(str(yr),"Y"))
 yy=y[sel];ref=(p[sel]>thr[sel])==yy
 months=t[sel].astype("datetime64[s]").astype("datetime64[M]")
 M=np.array([months==k for k in np.unique(months)],int)
 I=np.random.default_rng(20261216).integers(len(M),size=(4000,len(M)))
 f=lambda x:(M@x)[I].sum(1)
 gg={}
 for k,u in arms.items():
  g=(u[sel]>thr[sel])==yy;delta=g.astype(int)-ref
  ci=50*(f(delta*yy)/f(yy)+f(delta*~yy)/f(~yy)); L=50*(f(g*yy)/f(yy)+f(g*~yy)/f(~yy))
  gg[k]=dict(ba=float(50*(g[yy].mean()+g[~yy].mean())),brier=float(((u[sel]-yy)**2).mean()),repair=int((delta==1).sum()),harm=int((delta==-1).sum()),delta_ci=np.quantile(ci,[.025,.975]).tolist(),lower_abs=float(np.quantile(L,.05)))
 out[yr]=dict(n=int(sel.sum()),scores=gg)
print(json.dumps(out,indent=2))
