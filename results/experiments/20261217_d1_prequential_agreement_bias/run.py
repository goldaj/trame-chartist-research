"""Causal online bias by template-agreement state using the held-out historical monitor, not the reserve."""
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
with np.load(bank) as a:
    h=hashlib.sha256()
    for k in a.files:
        h.update(k.encode())
        h.update(a[k].tobytes())
    assert h.hexdigest()=="9b43ac67c01ec84a4d53fdd4f680b07df83ead3fe0014b1d3eb5f09295ceb7a0"
at = lambda yr: int(np.datetime64(f"{yr}-01-01", "s").astype(int))
with np.load(bank) as z:
    t,y,cut,prior,min5=[z[k] for k in ("t","y","additive","prior","price")]
assert t.max()<at(2022) and np.all(np.diff(t)>0)
keep=t>=at(2019)
t,y,cut,prior,min5=[v[keep] for v in (t,y,cut,prior,min5)]
def logit(p):
    p=np.clip(p,1e-8,1-1e-8)
    return np.log(p/(1-p))
score = logit(cut)-logit(prior)
train,mon = t<at(2020),t>=at(2020)
assert mon.sum()==731 and np.all(t[mon]%86400==0)
# Fixed online bias: score then learn after each outcome is available.
state=2*(cut>prior).astype(int)+(min5>prior).astype(int)
def probe(group,delay):
    states=4 if group else 1
    r=np.zeros(states); mass=np.zeros(states); pos=0
    pred=np.empty(len(t),dtype=bool)
    shrink=8.; decay=2**(-1/28)
    for i,ti in enumerate(t):
        while pos<i and t[pos]<=ti-delay:
            k=state[pos] if group else 0
            correction=4*r[k]/(mass[k]+shrink)
            error=float(y[pos])-expit(score[pos]+correction)
            r*=decay; mass*=decay
            r[k]+=error;mass[k]+=1
            pos+=1
        k=state[i] if group else 0
        pred[i]=score[i]+4*r[k]/(mass[k]+shrink)>0
    return pred[mon]
preds={"TWIN":cut[mon]>prior[mon], "global_online":probe(False,86400),
       "agreement_state":probe(True,86400),"day_delayed_state":probe(True,172800)}
b=preds["TWIN"]; y=y[mon]; t=t[mon]
def ba(p,q):
    return float((p[q].mean()+(~p[~q]).mean())/2)
day=t//604800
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
    return dict(ba=ba(p,y),versus_twin=float(np.dot(weights,delta)),
                ci=[float(x) for x in ci], changes=int(change.sum()),
                repairs=int((change&correct).sum()),harms=int((change&~correct).sum()),
                annual=[ba(p[t<at(2021)],y[t<at(2021)]),ba(p[t>=at(2021)],y[t>=at(2021)])])
print(json.dumps(dict(train=int(train.sum()),monitor=int(mon.sum()),rows={k:metrics(p) for k,p in preds.items()}),indent=2))
