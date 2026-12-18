from pathlib import Path
import hashlib, json, sys
import numpy as np
from scipy.special import logit
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

file=Path(sys.argv[1])
assert hashlib.sha256(file.read_bytes()).hexdigest()=="a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01"
with np.load(file) as data:
    t,y,p,p0=[data[k] for k in ("t","y","cut","prior")]
at=lambda yr:int(np.datetime64(f"{yr}-01-01","s").astype(int))
assert t.min()>=at(2017) and t.max()<at(2022) and (np.diff(t)>0).all() and (t%3600==0).all()
s=logit(p.clip(1e-8,1-1e-8))-logit(p0.clip(1e-8,1-1e-8))
train=t<at(2020)
test=~train
assert test.sum()==17520 and np.array_equal(s>0,p>p0)
def lag(h):
    x=t-3600*h
    pos=np.searchsorted(t,x)
    ok=t[pos]==x
    return np.where(ok,s[pos],0),ok
def context(delay):
    a=[lag(delay+i) for i in range(6)]
    vals,valid=map(np.asarray,zip(*a))
    all_valid=valid.all(0)
    d1=np.where(valid[0]&valid[1],vals[0]-vals[1],0)
    d4=np.where(valid[0]&valid[4],vals[0]-vals[4],0)
    agreement=np.where(all_valid,(np.sign(vals)==np.sign(vals[0])).mean(0),0)
    margin=np.where(all_valid,np.abs(vals).mean(0),0)
    return np.column_stack((s,d1,d4,agreement,margin,~all_valid))
def predict(x):
    fit=StandardScaler().fit(x[train])
    md=LogisticRegression(C=.1,max_iter=500,class_weight="balanced",random_state=6201)
    md.fit(fit.transform(x[train]),y[train])
    return md.predict(fit.transform(x[test])).astype(bool)
base=s[test]>0
Y=y[test].astype(bool)
tm=t[test]
_,ix=np.unique(tm//86400,return_inverse=True)
B=max(ix)+1
draw=np.random.default_rng(6201).integers(B,size=(1000,B))
den=np.array([np.bincount(ix,weights=Y==v,minlength=B) for v in (0,1)])
def ba(q,mask):
    return float((q[mask&Y].mean()+(~q[mask&~Y]).mean())/2)
def report(q):
    hit=q==Y; change=q!=base
    delta=hit.astype(int)-(base==Y)
    num=np.array([np.bincount(ix,weights=delta*(Y==v),minlength=B) for v in (0,1)])
    interval=np.quantile((num[:,draw].sum(-1)/den[:,draw].sum(-1)).mean(0),[.025,.975])
    return {"ba":ba(q,np.ones(len(Y),dtype=bool)),"year":{yr:ba(q,(tm>=at(yr))&(tm<at(yr+1))) for yr in (2020,2021)},
            "repairs":int((change&hit).sum()),"harms":int((change&~hit).sum()),"interval":interval.tolist()}
print(json.dumps({"train":int(train.sum()),"monitor":int(test.sum()),
    "rows":{k:report(v) for k,v in {"cut":base,"margin_only":predict(s[:,None]),
    "context":predict(context(0)),"late_context":predict(context(168))}.items()}},indent=2))
