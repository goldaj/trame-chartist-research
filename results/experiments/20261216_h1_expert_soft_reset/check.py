from pathlib import Path
from hashlib import sha1
import json,numpy as np,sys
source,loader=sys.argv[1:]
b=Path(source).read_bytes()
assert sha1(f"blob {len(b)}\0".encode()+b).hexdigest()=="3e99cbe5be5300b7d5a78c51104079e0eef7ddb5"
s=b.decode();stop="out={}\nfor yr";assert stop in s
sys.argv=[source,loader];ns={"__name__":"__frozen__"};exec(compile(s[:s.index(stop)],source,"exec"),ns)
t,y,thr,test,ready,arms=[ns[k] for k in ["t","y","thr","test","ready","arms"]]
assert np.all(t%3600==0)
sel=test&ready
Y=y[sel];T=t[sel];A=np.c_[arms["cut"][sel],arms["ordered_expand"][sel],arms["ordered_frozen"][sel]]
safe=np.clip(A,1e-6,1-1e-6)
anchor=np.array([.6,.2,.2])
def replay(y0,delay):
 soft=[];hard=[];weights=[]
 w=anchor.copy();j=0
 for i in range(len(T)):
  cutoff=T[i]-(1+delay)*3600
  while j<i and T[j]<=cutoff:
   likelihood=safe[j] if y0[j] else 1-safe[j]
   w*=likelihood; w/=w.sum();j+=1
  if i:
   w=15*w/16+anchor/16
  weights.append(w.copy())
  soft.append(float(A[i]@w))
  hard.append(float(A[i,np.argmax(w)]))
 return np.array(soft),np.array(hard),np.array(weights)
a,c,wa=replay(Y,0);d,_,wd=replay(Y,168)
e0=int(np.datetime64("2021-01-01","s").astype("int64"))
past=T<=e0
mut=Y^(T>=e0)
ma,mc,_=replay(mut,0);md,_,_=replay(mut,168)
for x,z in [(a,ma),(c,mc),(d,md)]: np.testing.assert_equal(x[past],z[past])
S=thr[sel]
pred={"cut":A[:,0],"anchor_fixed":A@anchor,"soft_online":a,"hard_online":c,"soft_delayed":d}
out={}
for year in ("2020","2021"):
 take=T.astype("datetime64[s]").astype("datetime64[Y]")==np.datetime64(year)
 yy=Y[take];base=(pred["cut"][take]>S[take])==yy
 month=T[take].astype("datetime64[s]").astype("datetime64[M]")
 M=np.array([month==u for u in np.unique(month)],int)
 I=np.random.default_rng(20261216).integers(len(M),size=(4000,len(M)))
 f=lambda v:(M@v)[I].sum(1)
 g={}
 for k,u in pred.items():
  g0=(u[take]>S[take])==yy;delta=g0.astype(int)-base
  ci=50*(f(delta*yy)/f(yy)+f(delta*~yy)/f(~yy))
  g[k]=dict(ba=float(50*(g0[yy].mean()+g0[~yy].mean())),brier=float(((u[take]-yy)**2).mean()),repair=int((delta==1).sum()),harm=int((delta==-1).sum()),delta_ci=np.quantile(ci,[.025,.975]).tolist())
 out[year]=dict(n=int(take.sum()),mean_weights=wa[take].mean(0).tolist(),soft_diff_fixed=int(((a[take]>S[take])!=(pred["anchor_fixed"][take]>S[take])).sum()),hard_diff_cut=int(((c[take]>S[take])!=(A[take,0]>S[take])).sum()),scores=g)
print(json.dumps(out,indent=2))
