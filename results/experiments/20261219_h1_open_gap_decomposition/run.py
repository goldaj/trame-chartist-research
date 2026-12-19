from decimal import Decimal
from pathlib import Path
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
import hashlib, json, sys

def date(x): return int(np.datetime64(x,"s").astype(int))
h=3600
bars={}; hashes={}
for m in range(1,7):
    month=f"2018-{m:02}"
    end=int((np.datetime64(month,"M")+1).astype("datetime64[s]").astype(int))
    data=(Path(sys.argv[1])/(month+".json")).read_bytes()
    hashes[month]=hashlib.sha256(data).hexdigest()
    d=json.loads(data)["data"]; assert d["pair"]=="BTC/USD"
    assert [int(r["timestamp"]) for r in d["ohlc"]]==list(range(date(month),end,h))
    for r in d["ohlc"]:
        t=int(r["timestamp"])+h
        q=tuple(Decimal(r[k]) for k in ("open","high","low","close","volume"))
        o,a,b,c,v=q
        assert t not in bars and all(j.is_finite() for j in q)
        assert 0<b<=min(o,c)<=max(o,c)<=a and v>=0
        bars[t]=q
bank=Path(sys.argv[2])
hashes["labels"]=hashlib.sha256(bank.read_bytes()).hexdigest()
assert hashes["labels"]=="a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01"
with np.load(bank,allow_pickle=False) as z:
    t=z["t"]; assert t.max()<date("2022-01-01")
    ts=[i for i,l in enumerate(t) if date("2018-01-01")<=l<date("2018-07-01") and l!=date("2018-04-01") and all(l-j*h in bars for j in range(29))]
    t=t[ts]; y=z["y"][ts].astype(bool)
assert np.array_equal(y,[bars[j][3]>bars[j-h][3] for j in t])
train=t<date("2018-04-01"); dev=~train
assert np.all(np.diff(t[dev])==h)
def feature(t):
    o,a,b,c,v=map(float,bars[t]); p=float(bars[t-h][3])
    return np.array([np.log(c/p),np.log(a/b),np.log1p(v),np.log(o/p)])
x=np.array([[feature(l-j*h) for j in (1,2,3)] for l in t])
stale=np.array([[feature(l-j*h)[-1] for j in (25,26,27)] for l in t])
base=x[:,:,:3].reshape(len(t),9)
W={"total":base,"ouverture":np.c_[base,x[:,:,3]],"retard24":np.c_[base,stale]}
pred={}
for k,Z in W.items():
    X=StandardScaler().fit(Z[train]).transform(Z)
    fit=LogisticRegression(C=1,random_state=1219,max_iter=500).fit(X[train],y[train])
    pred[k]=fit.predict_proba(X[dev])[:,1]>.5
q=y[dev]; n=len(q)
def ba(c,y):
    return .5*((c*y).sum(axis=-1)/y.sum(axis=-1)+(c*~y).sum(axis=-1)/(~y).sum(axis=-1))
rng=np.random.default_rng(1219)
I=((rng.integers(n,size=(2000,(n+23)//24,1))+np.arange(24))%n).reshape(2000,-1)[:,:n]
def cmp(name,ref):
    p=pred[name]; b=pred[ref]
    pc=p==q; bc=b==q
    delta=ba(pc[I],q[I])-ba(bc[I],q[I])
    return {"flips":int((p!=b).sum()),"repairs":int((pc&~bc).sum()),"harms":int((bc&~pc).sum()),"lower95_pp":float(100*np.quantile(delta,.05))}
out={"hashes":hashes,"train":int(train.sum()),"dev":n,"up_dev":int(q.sum()),"ba_pct":{k:float(100*ba(p==q,q)) for k,p in pred.items()},"against_total":cmp("ouverture","total"),"against_stale":cmp("ouverture","retard24")}
print(json.dumps(out,sort_keys=True,indent=2))
