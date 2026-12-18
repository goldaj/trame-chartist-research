"""Causal ensemble of fixed specialists compared to frozen and equal weights using the held-out historical monitor, not the reserve."""
import hashlib
import json
import sys
from pathlib import Path
import numpy as np

root, bank = map(Path, sys.argv[1:3])
assert hashlib.sha256(bank.read_bytes()).hexdigest() == "a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01"
at = lambda yr: int(np.datetime64(f"{yr}-01-01", "s").astype(int))
# Fixed menu: remove prior-only/constant votes, retain eight actual predictors.
names=("cut","hour","whole","min1","min5","only_shape","only_h1","min15")
with np.load(bank) as z:
    t, y, prior = [z[k] for k in ("t","y","prior")]
    V=np.stack([z[k] for k in names],axis=1)
assert t.max()<at(2022)
keep=t>=at(2019)
t,y,prior,V=[a[keep] for a in (t,y,prior,V)]
assert np.isfinite(V).all() and (V>=0).all() and (V<=1).all()
train,mon=t<at(2020),t>=at(2020)
assert mon.sum()==17520 and np.all(t[mon]%3600==0)
Y=y[:,None].astype(float)
loss=(V-Y)**2
def tilt(l):
    a=np.exp(-60*(l-l.min()))
    return a/a.sum()
fixed=tilt(loss[train].mean(axis=0))
adaptive=np.zeros((len(t),V.shape[1]))
L=np.zeros(V.shape[1]); j=0; last=None
for i,ti in enumerate(t):
    cutoff=ti-3600
    while j<i and t[j]<cutoff:
        decay=2**(-(t[j]-last)/(7*86400)) if last is not None else 0
        L=L*decay+(1-2**(-1/(7*24)))*loss[j]
        last=t[j];j+=1
    assert (not j or t[j-1]<cutoff) and (j==i or t[j]>=cutoff)
    decay=2**(-(cutoff-last)/(7*86400)) if last is not None else 0
    adaptive[i]=tilt(L*decay)
base=V[:,0]
rows={
    "CUT":base,
    "equal_protected":.5*base+.5*V.mean(1),
    "freeze_training_brier":.5*base+.5*(V@fixed),
    "prequential_brier":.5*base+.5*(V*adaptive).sum(1)}
preds={k:(p>prior)[mon] for k,p in rows.items()}
b=preds["CUT"]; y=y[mon]; t=t[mon]
def ba(p,q):
    return float((p[q].mean()+(~p[~q]).mean())/2)
day=t//86400
_,idx=np.unique(day,return_inverse=True)
weights=np.where(y,.5/y.sum(),.5/(~y).sum())
rng=np.random.default_rng(172050)
draw=rng.integers(0,max(idx)+1,size=(1000,max(idx)+1))
def metrics(p):
    change=p!=b
    correct=p==y
    delta=correct.astype(int)-(b==y)
    cell=np.stack([np.bincount(idx,weights=(delta*(y==cls)),minlength=max(idx)+1) for cls in (True,False)])
    den=np.stack([np.bincount(idx,weights=(y==cls),minlength=max(idx)+1) for cls in (True,False)])
    ci=np.quantile((cell[:,draw].sum(-1)/den[:,draw].sum(-1)).mean(0),[.025,.975])
    return dict(ba=ba(p,y),versus_cut=float(np.dot(weights,delta)),
                ci=[float(x) for x in ci], changes=int(change.sum()),
                repairs=int((change&correct).sum()),harms=int((change&~correct).sum()),
                annual=[ba(p[t<at(2021)],y[t<at(2021)]),ba(p[t>=at(2021)],y[t>=at(2021)])])
print(json.dumps(dict(train=int(train.sum()),monitor=int(mon.sum()),rows={k:metrics(p) for k,p in preds.items()}),indent=2))
