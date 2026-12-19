import hashlib, json, sys
from pathlib import Path
import numpy as np
D=86400
def start(y):return int(np.datetime64(f"{y}-01-01","s").astype(int))
V={};C={};hashes={}
for y in range(2017,2022):
 b=(Path(sys.argv[1] if y<2020 else sys.argv[2])/f"{y}.json").read_bytes()
 hashes[str(y)]=hashlib.sha256(b).hexdigest()
 x=json.loads(b)["data"]; assert x["pair"]=="BTC/USD"
 assert [int(r["timestamp"]) for r in x["ohlc"]]==list(range(start(y),start(y+1),D))
 for r in x["ohlc"]:
  t=int(r["timestamp"]);c=float(r["close"]);v=float(r["volume"])
  assert np.isfinite([c,v]).all() and c>0 and v>=0
  V[t]=v;C[t]=c
with np.load(sys.argv[3],allow_pickle=False) as z:
 hh=hashlib.sha256()
 for k in z.files:hh.update(k.encode());hh.update(z[k].tobytes())
 assert hh.hexdigest()=="9b43ac67c01ec84a4d53fdd4f680b07df83ead3fe0014b1d3eb5f09295ceb7a0"
 ticks=z["t"];assert ticks.max()<start(2022)
 i=np.array([i for i,t in enumerate(ticks) if t>=start(2018) and all(t-j*D in V for j in range(1,39))])
 t=ticks[i];y=z["y"][i]; pred=z["additive"][i]>z["prior"][i]
assert np.array_equal(y,[C[t0-D]>C[t0-2*D] for t0 in t])
def ratio(s):
 d=np.median([V[s-j*D] for j in range(1,29)])
 assert d>0
 return V[s]/d
x=np.array([ratio(p-3*D) for p in t]);old=np.array([ratio(p-10*D) for p in t])
tr=t<start(2020);dv=~tr
assert dv.sum()==731
th=float(np.quantile(x[tr],.95));q=y[dv];base=pred[dv]
def ba(p):return float(50*(p[q].mean()+(~p[~q]).mean()))
def audit(g):
 errs=g&(q!=base)
 oracle=base.copy();oracle[errs]=q[errs]
 return {"activations":int(g.sum()),"up_errors":int((errs&q).sum()),"down_errors":int((errs&~q).sum()),"oracle_BA":ba(oracle)}
res={"train":int(tr.sum()),"dev":int(dv.sum()),"train_ratio_95pct":th,"baseline":ba(base),
 "fresh":audit(x[dv]>=th),"stale_week_same_threshold":audit(old[dv]>=th),"btc_hashes":hashes,"bank_sha256":hh.hexdigest()}
print(json.dumps(res,indent=2))
