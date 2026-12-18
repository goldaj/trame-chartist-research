"""Causal direction-dependent exit grammar using the held-out historical monitor, not the reserve."""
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
    h = hashlib.sha256()
    for k in a.files:
        h.update(k.encode())
        h.update(a[k].tobytes())
    assert h.hexdigest() == "9b43ac67c01ec84a4d53fdd4f680b07df83ead3fe0014b1d3eb5f09295ceb7a0"
at = lambda yr: int(np.datetime64(f"{yr}-01-01", "s").astype(int))
parts = []
for yr in (2018, 2019, 2020, 2021):
    raw = pd.read_csv(root / "input" / f"BTCUSD_bitstamp_1min_{yr}.csv.gz", usecols=["datetime_utc","close"])
    ts = pd.to_datetime(raw.pop("datetime_utc"), utc=True).astype("int64").to_numpy() // 10**9
    assert np.all(np.diff(ts)>0) and at(yr)<=ts[0]<=ts[-1]<at(yr+1)
    parts.append(pd.Series(raw.close.to_numpy(), index=ts))
cl = pd.concat(parts)
with np.load(bank) as z:
    t, y, cut, prior = [z[k] for k in ("t","y","additive","prior")]
assert t.max() < at(2022)
keep = t >= at(2019)
t, y, cut, prior = [a[keep] for a in (t,y,cut,prior)]
p = cl.reindex((t[:,None]-3*86400-60+1800*np.arange(97)).ravel()).to_numpy().reshape(-1,97)
assert np.isfinite(p).all() and (p>0).all()
def logit(p):
    p=np.clip(p,1e-8,1-1e-8)
    return np.log(p/(1-p))
score = logit(cut)-logit(prior)
train,mon = t<at(2020),t>=at(2020)
assert mon.sum()==731 and np.all(t[mon]%86400==0)
# Prespecified sign-dependent event alphabet. Threshold is fixed at day's opening
# from the prior day's median absolute half-hour return, times three.
# After each exit, tilt the next rule for or against the previous event.
# Sequence features, model size and fitting budget identical for every arm.
R=np.diff(np.log(p),axis=1)
threshold=np.maximum(3*np.median(np.abs(R[:,:48]),axis=1),1e-5)
day_move=np.clip(R[:,48:].sum(1)/threshold,-8,8)
def basis(tilt):
    data=[]
    for row,h,net,margin in zip(R[:,48:],threshold,day_move,score):
        out=[]
        cum=0.0
        prior=0
        since=0
        for ri in row:
            since+=1; cum+=ri
            up=h*(1-tilt*prior)
            down=h*(1+tilt*prior)
            if cum>=up or cum<=-down:
                event=1 if cum>=up else -1
                out.append((event,since))
                cum=0.0; since=0; prior=event
        signs=[s for s,_ in out]
        pers=sum(a*b for a,b in zip(signs,signs[1:]))/max(len(signs)-1,1)
        tempo=sum(s/d for s,d in out)/max(len(out),1)
        data.append([net,sum(signs)/max(len(signs),1),pers,tempo,tempo*margin])
    return np.array(data)
X={"last_day_only":day_move[:,None],
   "symmetric_threshold":basis(0.0),
   "favor_continuation":basis(0.25),
   "favor_reversal":basis(-0.25)}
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
rng=np.random.default_rng(172039)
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
