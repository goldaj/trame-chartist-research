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
week=(t-t[0])//604800; n=int(week.max())+1
ix=np.random.default_rng(20219).integers(0,n,(5000,n))
up=np.bincount(week,weights=y,minlength=n)[ix].sum(1)
dn=np.bincount(week,weights=~y,minlength=n)[ix].sum(1)
assert (up>0).all() and (dn>0).all()
def vals(a,b):
 v=a.astype(int)-b.astype(int)
 pos=np.bincount(week,weights=v*y,minlength=n)[ix].sum(1)
 neg=np.bincount(week,weights=-v*~y,minlength=n)[ix].sum(1)
 return 50*(pos/up+neg/dn)
obs=np.array([ba(y,a)-ba(y,b) for a,b in zip(C,S)])
boot=np.stack([vals(a,b) for a,b in zip(C,S)])
delta=boot-obs[:,None]
pen=np.quantile(delta.max(axis=0),.95)
sep=np.quantile(delta,.95,axis=1)
assert (pen>=sep-1e-10).all()
out={"parent_sha256":checks,"n":len(t),"blocks":n,"observed_pp":obs.tolist(),
 "joint_penalty_pp":float(pen),"one_sided_lower_joint_pp":(obs-pen).tolist(),
 "one_sided_lower_individual_pp":(obs-sep).tolist(),"bootstrap_score_corr":np.corrcoef(boot).tolist()}
print(json.dumps(out,indent=2))
