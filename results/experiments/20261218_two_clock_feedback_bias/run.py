"""Chronological feedback of settled probability residuals on frozen BTC baselines."""
import hashlib
import json
from pathlib import Path
import sys
import numpy as np
from scipy.special import expit, logit
at=lambda y:int(np.datetime64(f"{y}-01-01","s").astype(int))
paths=list(map(Path,sys.argv[1:]))
out={}
for path,step,basekey,block in zip(paths,[3600,86400],["cut","additive"],[86400,604800],strict=True):
 with np.load(path) as a:
  if step == 3600:
   assert hashlib.sha256(path.read_bytes()).hexdigest()=="a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01"
  else:
   h=hashlib.sha256()
   for key in a.files:
    h.update(key.encode());h.update(a[key].tobytes())
   assert h.hexdigest()=="9b43ac67c01ec84a4d53fdd4f680b07df83ead3fe0014b1d3eb5f09295ceb7a0"
  t,y,p,p0=[a[key] for key in ("t","y",basekey,"prior")]
 assert t.min()>=at(2017) and t.max()<at(2022) and (np.diff(t)>0).all() and (t%step==0).all()
 tr=t<at(2020); te=~tr
 assert int(te.sum())==({3600:17520,86400:731}[step])
 prob=lambda v:logit(np.clip(v,1e-8,1-1e-8))
 score=prob(p)-prob(p0)
 err=y-expit(score)
 idx=np.flatnonzero(te)
 base=p[te]>p0[te]
 assert np.array_equal(base,score[te]>0)
 def state(half,delay):
  q=np.empty(len(t))
  q[0]=err[0]
  for i in range(1,len(t)):
   alpha=-np.expm1(-(t[i]-t[i-1])*np.log(2)/(half*86400))
   q[i]=(1-alpha)*q[i-1]+alpha*err[i]
  latest=np.searchsorted(t,t[te]-step-delay,side="right")-1
  assert (latest>=0).all() and (t[latest]<=t[te]-step-delay).all()
  return q[latest], q[tr][-1]
 pred={"baseline":base}
 for half in [28,91]:
  for key,lag in [("online",0),("late",7*86400),("frozen",0)]:
   est,freeze=state(half,lag)
   if key=="frozen":est=np.full(est.shape,freeze)
   pred[f"{key}_{half}"]=score[te]+2*est>0
 Y,tm=y[te],t[te]
 _,ix=np.unique(tm//block,return_inverse=True)
 rg=np.random.default_rng(413913)
 draw=rg.integers(0,max(ix)+1,size=(1000,max(ix)+1))
 def ba(q,sel):return float((q[sel&Y].mean()+(~q[sel&~Y]).mean())/2)
 def report(q):
  change=q!=base; correct=q==Y; delta=correct.astype(int)-(base==Y)
  den=np.stack([np.bincount(ix,weights=Y==k,minlength=max(ix)+1) for k in (0,1)])
  num=np.stack([np.bincount(ix,weights=delta*(Y==k),minlength=max(ix)+1) for k in (0,1)])
  ci=np.quantile((num[:,draw].sum(-1)/den[:,draw].sum(-1)).mean(0),[.025,.975])
  return {"ba":ba(q,np.ones(len(q),bool)),"year":{yr:ba(q,(tm>=at(yr))&(tm<at(yr+1))) for yr in (2020,2021)},
          "repairs":int((change&correct).sum()),"harms":int((change&~correct).sum()),"ci":ci.tolist()}
 out[str(step)]=dict(train=int(tr.sum()),monitor=int(te.sum()),rows={k:report(q) for k,q in pred.items()})
print(json.dumps(out,indent=2))
