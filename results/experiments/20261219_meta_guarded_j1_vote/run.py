"""Replay exactly three immutable parent scripts; emit aggregates only."""
from pathlib import Path
import contextlib,hashlib,io,json,runpy,sys
import numpy as np
paths=sys.argv[1:4]; supplied=sys.argv[4:]; assert len(supplied)==3
results=[]; reports=[]; checks=[]
for file, key, expected in zip(paths,("order","polar_recent","first_returns"),(52.28356497200718,52.6695036745288,51.8485822505923)):
 checks.append(hashlib.sha256(Path(file).read_bytes()).hexdigest())
 sys.argv=[file,*supplied]
 buffer=io.StringIO()
 with contextlib.redirect_stdout(buffer):
  g=runpy.run_path(file)
 doc=json.loads(buffer.getvalue()); assert doc["status"]=="scored after exact labels" and doc["dev"]==731
 assert abs(doc["rows"][key]["ba"]-expected)<1e-10
 reports.append((np.asarray(g["t"][g["dv"]]),np.asarray(g["q"]),np.asarray(g["pred"]["TWIN"])))
 results.append((np.asarray(g["pred"][key]),np.asarray(g["pred"]["static"])))
t,y,base=reports[0]
for item in reports[1:]: assert all(np.array_equal(a,b) for a,b in zip(item,reports[0]))
C,S=np.array(results).transpose(1,0,2); assert (C.dtype==S.dtype==bool)
def ba(y,p): return float(50*(p[y].mean()+(~p[~y]).mean()))
assert np.all(np.diff(t)==86400)
def route(majority,delay):
 flips=majority!=base; chosen=base.copy(); examined=np.zeros(len(t),int)
 for j, close in enumerate(t):
  origin=close-86400
  known=np.flatnonzero(flips & (t < origin-delay*86400))[-28:]
  examined[j]=len(known)
  if flips[j] and len(known)>=12 and 5*int((majority[known]==y[known]).sum())>=3*len(known):
   chosen[j]=majority[j]
 return chosen,examined
majority=C.sum(0)>=2; pseudo=S.sum(0)>=2
primary,history=route(majority,0); neg,_=route(majority,7); ctl,_=route(pseudo,0)
preds={"TWIN":base,"majority":majority,"guarded":primary,"delay7":neg,"content_guarded":ctl}
start=int(np.datetime64("2021-01-01","s").astype(int))
out={}
for k,m in {"pooled":np.ones(len(t),bool),"2020":t<start,"2021":t>=start}.items():
 q=y[m]; b=base[m]; day=(t[m]-t[m][0])//604800; n=int(day.max())+1
 idx=np.random.default_rng(20219).integers(0,n,(2000,n))
 def bound(a,r):
  change=a.astype(int)-r.astype(int)
  cells=np.array([np.bincount(day,weights=w,minlength=n) for w in [q,~q,change*q,-change*~q]])
  up,dn,dp,dm=cells[:,idx].sum(2)
  assert (up>0).all() and (dn>0).all()
  return float(np.quantile(50*(dp/up+dm/dn),.05))
 out[k]={"n":int(m.sum()),"majority_disagreements":int((majority[m]!=b).sum()),
  "warmed":int((history[m]>=12).sum()),
  "rows":{j:{"ba":ba(q,p[m]),"flips":int((p[m]!=b).sum()),
   "repairs":int(((p[m]==q)&(b!=q)).sum()),"harms":int(((p[m]!=q)&(b==q)).sum()),
   "lower95_vs_TWIN_pp":bound(p[m],b)} for j,p in preds.items()},
  "paired_guard_lower95_pp":{j:bound(primary[m],p[m]) for j,p in preds.items() if j!="guarded"}}
print(json.dumps({"parent_sha256":checks,"rows":out},indent=2))
