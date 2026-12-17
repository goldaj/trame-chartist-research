"""Fixed daily secured repo dispersion audit using the held-out historical monitor, not the reserve."""
import hashlib
import json
import sys
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.optimize import minimize
from scipy.special import expit
from sklearn.preprocessing import StandardScaler

source, bank = map(Path, sys.argv[1:3])
with np.load(bank) as a:
    h = hashlib.sha256()
    for k in a.files:
        h.update(k.encode())
        h.update(a[k].tobytes())
    assert h.hexdigest() == "9b43ac67c01ec84a4d53fdd4f680b07df83ead3fe0014b1d3eb5f09295ceb7a0"
    t,y,cut,prior=[a[k] for k in ("t","y","additive","prior")]
at = lambda yr: int(np.datetime64(f"{yr}-01-01", "s").astype(int))
assert t.max()<at(2022)
keep=t>=at(2020)
t,y,cut,prior=[a[keep] for a in (t,y,cut,prior)]
df=pd.read_csv(source).sort_values("avail")
assert len(df)==500 and df.avail.is_unique
assert df.avail.min()>=at(2020) and df.avail.max()<at(2022)
def token(field, extra_days=0):
    # Explicitly quarantine incomplete rows. The common complete-case source mask
    # ensures median and tail are compared at the same releases.
    z=df[df["tail"].notna() & df["median"].notna()]
    avail=z.avail.to_numpy()+extra_days*86400
    a=z[field].to_numpy()
    rank=np.array([np.nan if j<20 else ((a[j-20:j]<v).sum()+.5*(a[j-20:j]==v).sum())/20-.5 for j,v in enumerate(a)])
    now=t-86400
    i=np.searchsorted(avail,now,side="right")-1
    j=np.maximum(i,0)
    active=(i>=0)&(now-avail[j]<=5*86400)&np.isfinite(rank[j])
    assert np.all(avail[j[active]]<=now[active])
    return np.where(active,rank[j],0.),active.astype(float)
def logit(p):
    p=np.clip(p,1e-8,1-1e-8)
    return np.log(p/(1-p))
score = logit(cut)-logit(prior)
train,mon=t<at(2021),t>=at(2021)
assert (int(train.sum()),int(mon.sum()))==(366,365)
z,act=token("tail"); m,ma=token("median"); sh,sa=token("tail",7)
assert np.array_equal(act,ma)
X={"availability":(act*score)[:,None],
   "tail_width":np.column_stack((z,z*score,act*score)),
   "median_spread":np.column_stack((m,m*score,act*score)),
   "delayed_tail":np.column_stack((sh,sh*score,sa*score))}
def predict(x):
    sx=StandardScaler().fit(x[train])
    a=sx.transform(x[train])
    def obj(b):
        v=score[train]+a@b
        return float(np.mean(np.logaddexp(0,v)-y[train]*v)+.05*np.dot(b,b)),a.T@(expit(v)-y[train])/len(v)+.1*b
    opt=minimize(obj,np.zeros(a.shape[1]),method="BFGS",jac=True)
    assert opt.success
    return score[mon]+sx.transform(x[mon])@opt.x>0
preds={"TWIN":cut[mon]>prior[mon],**{k:predict(v) for k,v in X.items()}}
b=preds["TWIN"]; y=y[mon]; t=t[mon]
def ba(p,q):
    return float((p[q].mean()+(~p[~q]).mean())/2)
day=t//604800
_,idx=np.unique(day,return_inverse=True)
weights=np.where(y,.5/y.sum(),.5/(~y).sum())
rng=np.random.default_rng(172009)
draw=rng.integers(0,max(idx)+1,size=(1000,max(idx)+1))
def metrics(p):
    change=p!=b
    correct=p==y
    delta=correct.astype(int)-(b==y)
    cell=np.stack([np.bincount(idx,weights=(delta*(y==cls)),minlength=max(idx)+1) for cls in (True,False)])
    den=np.stack([np.bincount(idx,weights=(y==cls),minlength=max(idx)+1) for cls in (True,False)])
    ci=np.quantile((cell[:,draw].sum(-1)/den[:,draw].sum(-1)).mean(0),[.025,.975])
    return dict(ba=ba(p,y),versus_twin=float(np.dot(weights,delta)),
                ci=[float(x) for x in ci], changes=int(change.sum()),
                repairs=int((change&correct).sum()),harms=int((change&~correct).sum()),
                halves=[ba(p[:182],y[:182]),ba(p[182:],y[182:])])
print(json.dumps(dict(train=int(train.sum()),monitor=int(mon.sum()),active=int(act[mon].sum()),delayed_active=int(sa[mon].sum()), rows={k:metrics(p) for k,p in preds.items()}),indent=2))
