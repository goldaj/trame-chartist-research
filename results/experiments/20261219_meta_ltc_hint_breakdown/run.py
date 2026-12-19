"""Paired decomposition of the locked LTC pilot, no exposure of case predictions."""
from pathlib import Path
import contextlib,hashlib,io,json,runpy,sys
import numpy as np
parent=Path(sys.argv[1]);sys.argv=sys.argv[1:]
b=io.StringIO()
with contextlib.redirect_stdout(b):
 p=runpy.run_path(str(parent))
doc=json.loads(b.getvalue())
assert abs(doc["rows"]["ltc_residual"]["ba"]-57.150240692954256)<1e-10
z=p["pred"];q=p["q"];t=p["t"][p["dv"]];x=z["ltc_residual"];base=z["TWIN"];native=z["static"]
assert len(t)==731 and np.all(np.diff(t)==86400)
def ba(y, a):return 50*(a[y].mean()+(~a[~y]).mean())
out={}
for m,mask in {"all":np.ones(len(t),bool),"2020":t<p["date"](2021),"2021":t>=p["date"](2021)}.items():
 out[m]={"n":int(mask.sum()),"ba":{k:float(ba(q[mask],v[mask])) for k,v in z.items()},"against":{}}
 for name, a in z.items():
  if name=="ltc_residual":continue
  by={}
  for y,k in [(True,"up"),(False,"not_up")]:
   g=(q==y)&mask
   r=int((g&(x==q)&(a!=q)).sum()); h=int((g&(x!=q)&(a==q)).sum())
   by[k]={"n":int(g.sum()),"repairs":r,"harms":h,"delta_recall_pp":100*(r-h)/g.sum(),"pooled_ba_contrib_pp":50*(r-h)/int((q==y).sum())}
  out[m]["against"][name]=by
 A=(x!=base)&mask;B=(native!=base)&mask
 out[m]["overlap"]={"LTC_flips_vs_TWIN":int(A.sum()),"native_flips_vs_TWIN":int(B.sum()),"both":int((A&B).sum()),
  "only_LTC":int((A&~B).sum()),"only_native":int((B&~A).sum())}
for name in ("TWIN","static","stale_week"):
 ba_delta=out["all"]["ba"]["ltc_residual"]-out["all"]["ba"][name]
 assert abs(sum(v["pooled_ba_contrib_pp"] for m in ("2020","2021") for v in out[m]["against"][name].values())-ba_delta)<1e-9
print(json.dumps({"parent_sha256":hashlib.sha256(parent.read_bytes()).hexdigest(),"rows":out},indent=2))
