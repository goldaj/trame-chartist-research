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
def measure(mask, P):
 r=base[mask]; z=y[mask]; p=P[:,mask]; fixes=(p==z)[:,r!=z]
 n=fixes.sum(axis=0); allfix=(p==z).any(0)&(r!=z)
 oracle=np.where(allfix,z,r); majority=p.sum(axis=0)>=2
 def jac(i,j):
  u=(fixes[i]|fixes[j]).sum()
  return float((fixes[i]&fixes[j]).sum()/u) if u else None
 return {"fixes_hist":np.bincount(n,minlength=4).tolist(),"jaccard":[jac(0,1),jac(0,2),jac(1,2)],
          "oracle_ba":ba(z,oracle),"majority_ba":ba(z,majority)}
out={}; start=int(np.datetime64("2021-01-01","s").astype(int))
for k, mask in {"pooled":np.ones(len(t),bool),"2020":t<start,"2021":t>=start}.items():
 out[k]={"n":int(mask.sum()),"TWIN":ba(y[mask],base[mask]),"grammar":measure(mask,C),"content":measure(mask,S)}
print(json.dumps({"parent_sha256":checks,"rows":out},indent=2))
