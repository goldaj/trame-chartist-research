"""Closed-label online calibration by UTC quarter-day using the held-out historical monitor, not the reserve."""
import hashlib
import json
import sys
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.optimize import minimize
from scipy.special import expit
from sklearn.preprocessing import StandardScaler

root, bank = map(Path, sys.argv[1:3])
assert hashlib.sha256(bank.read_bytes()).hexdigest() == "a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01"
at = lambda yr: int(np.datetime64(f"{yr}-01-01", "s").astype(int))
with np.load(bank) as z:
    t, y, cut, prior = [z[k] for k in ("t","y","cut","prior")]
assert t.max() < at(2022)
keep = t >= at(2019)
t, y, cut, prior = [a[keep] for a in (t,y,cut,prior)]
def logit(p):
    p=np.clip(p,1e-8,1-1e-8)
    return np.log(p/(1-p))
score = logit(cut)-logit(prior)
train,mon = t<at(2020),t>=at(2020)
assert mon.sum()==17520 and np.all(t[mon]%3600==0)
# Prespecified two-week causal residual memory. Model guesses a target
# that closes at t, at decision boundary t-3600. Accept only resolved targets
# with t_old STRICTLY smaller than that boundary, regardless of ties.
phase=lambda T: ((T//3600)%24)//6
err=y.astype(float)-cut
four=np.zeros(4)
g=0.0
feat=np.zeros((len(t),3))
j=0; last_updated=None
for i, ti in enumerate(t):
    cutoff=ti-3600
    while j<i and t[j]<cutoff:
        decay=2**(-(t[j]-last_updated)/(14*86400)) if last_updated is not None else 0
        g=g*decay+(1-2**(-1/(14*24)))*err[j]
        four*=decay
        four[phase(t[j])]+=(1-2**(-1/(14*6)))*err[j]
        last_updated=t[j]
        j+=1
    assert (not j or t[j-1]<cutoff) and (j==i or t[j]>=cutoff)
    decay=2**(-(cutoff-last_updated)/(14*86400)) if last_updated is not None else 0
    cur=phase(ti)
    feat[i]=[decay*g,decay*(four[cur]-g),decay*(four[(cur+2)%4]-g)]
X={"global_feedback":feat[:,[0]],
   "same_quarter_feedback":feat[:,[0,1]],
   "opposite_quarter_feedback":feat[:,[0,2]]}
def predict(x):
    sx=StandardScaler().fit(x[train])
    a=sx.transform(x[train])
    def obj(b):
        z=score[train]+a@b
        return float(np.mean(np.logaddexp(0,z)-y[train]*z)+.05*np.dot(b,b)),a.T@(expit(z)-y[train])/len(z)+.1*b
    opt=minimize(obj,np.zeros(a.shape[1]),method="BFGS",jac=True)
    assert opt.success
    return score[mon]+sx.transform(x[mon])@opt.x>0
preds={"CUT":cut[mon]>prior[mon],**{k:predict(v) for k,v in X.items()}}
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
