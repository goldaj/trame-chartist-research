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
def pred(A,Y,model,mode,reverse):
 r=Y.astype(float)-p
 trn=np.flatnonzero(tr&ready)
 ix=np.flatnonzero(test)
 keys=A[model]; evals=A["reverse"] if reverse else keys
 v=np.bincount(keys[trn],minlength=32)
 g=np.bincount(keys[trn],weights=r[trn],minlength=32)
 n=len(trn);j=0;z=p.copy()
 for i,where in enumerate(ix):
  while mode=="expand" and j<i and t[ix[j]]<=t[where]-h:
   q=ix[j];j+=1
   if not ready[q]:continue
   v[keys[q]]+=1;g[keys[q]]+=r[q];n+=1
  if ready[where]:z[where]=np.clip(p[where]+.5*g[evals[where]]/(v[evals[where]]+.1*n),0,1)
 return z
arms={"twin":p}
for model,mode,rev in [("side","expand",False),("count","expand",False),("ordered","expand",False),("ordered","frozen",False),("ordered","expand",True)]:
 a=pred(A0,y,model,mode,rev)
 b=pred(A1,ys,model,mode,rev)
 np.testing.assert_equal(a[t<=e0],b[t<=e0])
 arms[("reverse" if rev else model)+"_"+mode]=a
out={}
for yr in (2020,2021):
 sel=test&ready&(t.astype("datetime64[s]").astype("datetime64[Y]")==np.datetime64(str(yr),"Y"))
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
 out[yr]=dict(n=int(sel.sum()),scores=gg,word_states=np.bincount(A0["ordered"][sel]%16,minlength=16).tolist(),rotation_changes=int((sel&(A0["ordered"]!=A0["reverse"])).sum()),decision_changes=int(((arms["ordered_expand"][sel]>thr[sel])!=(arms["reverse_expand"][sel]>thr[sel])).sum()))
print(json.dumps(out,indent=2))
