from decimal import Decimal
from pathlib import Path
import contextlib,hashlib,io,json,runpy,sys
import numpy as np
from scipy.optimize import minimize
from scipy.special import expit
from sklearn.preprocessing import StandardScaler
p,oldbars,newbars,bank=sys.argv[1:]
sys.argv=[p,oldbars,bank]
with contextlib.redirect_stdout(io.StringIO()):
 old=runpy.run_path(p)
assert abs(old["out"]["native"]["ba"]-55.55275005599349)<1e-10
h=3600
def dt(s):return int(np.datetime64(s,"s").astype(int))
C={};H={}
for month in ("2019-08","2019-09","2019-11","2019-12"):
 raw=(Path(newbars)/(month+".json")).read_bytes();H[month]=hashlib.sha256(raw).hexdigest()
 x=json.loads(raw)["data"];assert x["pair"]=="BTC/USD"
 for row in x["ohlc"]:
  t=int(row["timestamp"])+h;c=Decimal(row["close"])
  assert c.is_finite() and c>0 and t not in C and t%h==0 and str(np.datetime64(t-h,"s"))[:7]==month
  C[t]=c
with np.load(bank,allow_pickle=False) as z:
 k=z["t"]; assert k.max()<dt("2022-01-01")
 i=np.array([i for i,v in enumerate(k) if ((dt("2019-08-01")<=v<dt("2019-10-01")) or (dt("2019-11-01")<=v<dt("2020-01-01"))) and all(v-j*h in C for j in range(26))])
 t=k[i]; y=z["y"][i]; cut=z["cut"][i]>z["prior"][i]
assert np.array_equal(y,[C[v]>C[v-h] for v in t])
tr=t<dt("2019-10-01");de=~tr
W=[]
for t0 in t-h:
 r=np.diff(np.log([float(C[t0-k*h]) for k in range(24,-1,-1)]));w=r[12:]
 W.append(np.r_[np.quantile(w,[0,.25,.5,.75,1]),w[-1],w@w])
W=np.array(W);n=int(tr.sum())
oldW=np.asarray(old["W"])[old["tr"]];oldy=old["y"][old["tr"]]
assert n<len(oldy)
def fit(A,Y):
 z=StandardScaler().fit(A);X=z.transform(A);Z=z.transform(W[de])
 X=np.c_[np.ones(len(A)),X];Z=np.c_[np.ones(len(Z)),Z]
 def fn(w):
  l=X@w
  return (np.mean(np.logaddexp(0,l)-Y*l)+.0015*(w[1:]@w[1:]),X.T@(expit(l)-Y)/len(Y)+.003*np.r_[0,w[1:]])
 opt=minimize(fn,np.zeros(X.shape[1]),method="L-BFGS-B",jac=True,options={"ftol":1e-12});assert opt.success
 return Z@opt.x>0
q=y[de]; ref=cut[de]; day=(t[de]-t[de][0])//604800; k=int(day.max())+1
ix=np.random.default_rng(7611).integers(0,k,(2000,k))
def ba(a):return float(50*(a[q].mean()+(~a[~q]).mean()))
def bound(a,b):
 d=a.astype(int)-b.astype(int)
 stats=np.array([np.bincount(day,weights=w,minlength=k) for w in [q,~q,d*q,-d*~q]])
 up,down,rup,rdown=stats[:,ix].sum(axis=2)
 assert (up>0).all() and (down>0).all()
 return float(np.quantile(50*(rup/up+rdown/down),.05))
a={"CUT":ref,"old_full":fit(oldW,oldy),"old_equal":fit(oldW[-n:],oldy[-n:]),"recent_equal":fit(W[tr],y[tr])}
out={k:{"ba":ba(v),"repairs":int(((v==q)&(ref!=q)).sum()),"harms":int(((v!=q)&(ref==q)).sum()),"lower95_vs_CUT_pp":bound(v,ref)} for k,v in a.items()}
pair={k:bound(a["old_full"],a[k]) for k in ("old_equal","recent_equal")}
pair["older_vs_recent_same_n"]=bound(a["old_equal"],a["recent_equal"])
print(json.dumps({"train_old":len(oldy),"train_equal":n,"dev":int(de.sum()),"hashes_2019":H,"hashes_2018":old["H"],"bank_sha256":old["bh"],"parent_sha256":hashlib.sha256(Path(p).read_bytes()).hexdigest(),"rows":out,"lower_pair_pp":pair},indent=2))
