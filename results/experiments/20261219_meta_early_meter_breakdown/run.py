"""Disaggregate a frozen early event-meter experiment; publish only aggregates."""
from pathlib import Path
import contextlib,hashlib,io,json,runpy,sys
import numpy as np
parent=Path(sys.argv[1])
digest=hashlib.sha256(parent.read_bytes()).hexdigest()
sys.argv=sys.argv[1:]
b=io.StringIO()
with contextlib.redirect_stdout(b):
 p=runpy.run_path(str(parent))
doc=json.loads(b.getvalue())
assert abs(doc["rows"]["events"]["ba"]-55.035680641689524)<1e-10
assert abs(doc["rows"]["fixed_clock"]["ba"]-53.91685953311081)<1e-10
t=p["t"][p["de"]];y=p["q"];a=p["a"]["events"];b=p["a"]["fixed_clock"]
assert len(t)==2184 and np.all(np.diff(t)==3600)
correct=(a==y); baseline=(b==y)
def stat(mask, cls):
 group=mask&(y==cls); n=int(group.sum())
 r=int((group&correct&~baseline).sum()); h=int((group&~correct&baseline).sum())
 return {"n":n,"repairs":r,"harms":h,"class_delta":50*(r-h)/n,"pooled_portion":50*(r-h)/int((y==cls).sum())}
months=t.astype("datetime64[s]").astype("datetime64[M]").astype(str)
out={}
for m in ["2018-04","2018-05","2018-06","all"]:
 mask=(months==m if m!="all" else np.ones(len(y),bool))
 pairs={label:stat(mask,cls) for label,cls in [("up",True),("not_up",False)]}
 out[m]=dict(by_class=pairs,delta_ba_pp=sum(x["class_delta"] for x in pairs.values()),pooled_contrib_pp=sum(x["pooled_portion"] for x in pairs.values()))
assert abs(sum(out[m]["pooled_contrib_pp"] for m in out if m!="all")-out["all"]["delta_ba_pp"])<1e-10
print(json.dumps({"parent_sha256":digest,"rows":out},indent=2))
