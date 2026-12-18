"""Descriptive monthly tail audit, frozen traces only."""
import json, sys, hashlib
from pathlib import Path
import numpy as np

def load(path,hours,base,names):
 p=Path(path)
 with np.load(p,allow_pickle=False) as z:
  hs=hashlib.sha256()
  if hours==1: hs.update(p.read_bytes())
  else:
   for k in z.files: hs.update(k.encode()); hs.update(z[k].tobytes())
  assert hs.hexdigest()==(
   "a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01" if hours==1
   else "9b43ac67c01ec84a4d53fdd4f680b07df83ead3fe0014b1d3eb5f09295ceb7a0")
  t=z["t"]; assert t.max()<int(np.datetime64("2022-01-01","s").astype(int))
  d=int(np.datetime64("2020-01-01","s").astype(int))
  keep=t<d; t=t[keep]; pp=z["prior"][keep]
  q=np.column_stack([z[k][keep] for k in (base,*names)])
  assert np.isfinite(q).all() and np.isfinite(pp).all()
  y=z["y"][keep]; assert y.dtype==bool
 assert np.all(np.diff(t)>0) and np.all(t%(hours*3600)==0)
 ap=q>pp[:,None]
 return t,y,ap[:,0],ap[:,1:],hs.hexdigest()

def measure(y,p):
 tn=int((~y&~p).sum());fp=int((~y&p).sum());fn=int((y&~p).sum());tp=int((y&p).sum())
 return {"tn":tn,"fp":fp,"fn":fn,"tp":tp,"n":len(y),"ba":50*(tn/(tn+fp)+tp/(tp+fn))}
def run(path,hour,b):
 t,y,p,_,h=load(path,hour,b,())
 # load() trims after 2019 for other studies; use verified hashes to re-open strictly bounded pre-2022 bank.
 with np.load(path,allow_pickle=False) as z:
  t=z["t"]; assert t.max()<int(np.datetime64("2022-01-01","s").astype(int))
  y=z["y"];p=z[b]>z["prior"]
 months=t.astype("datetime64[s]").astype("datetime64[M]")
 cols={}
 for m in np.arange(np.datetime64("2017-01","M"),np.datetime64("2022-01","M")):
  a=months==m; c=measure(y[a],p[a])
  expect=(int((m+1).astype("datetime64[s]").astype(int))-int(m.astype("datetime64[s]").astype(int)))//(hour*3600)
  c["missing_from_utc_grid"]=expect-c["n"]; cols[str(m)]=c
 assert sum(x["n"] for x in cols.values())==len(t)
 def summ(c):
  v=np.array([i["ba"] for i in c])
  return {"median":float(np.median(v)),"min":float(v.min()),"max":float(v.max()),"count_at_least_60":int((v>=60).sum())}
 x=np.array([c["ba"]>=60 for c in cols.values()])
 m=(months>=np.datetime64("2020-01","M"))
 return {"bank_sha256":h,"pool_before_2020":measure(y[~m],p[~m]),"pool_monitor_2020_21":measure(y[m],p[m]),
   "annual":{str(year):summ([c for k,c in cols.items() if k.startswith(str(year))]) for year in range(2017,2022)},
   "transition_counts":{"total":len(x)-1,"earlier_ge60":int(x[:-1].sum()),"later_ge60":int(x[1:].sum()),"both":int((x[:-1]&x[1:]).sum())},
   "months_ge60":[k for k,c in cols.items() if c["ba"]>=60],"months":cols}
print(json.dumps({"H+1":run(sys.argv[1],1,"cut"),"J+1":run(sys.argv[2],24,"additive")},indent=2))
