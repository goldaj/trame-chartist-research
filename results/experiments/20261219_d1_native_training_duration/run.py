from pathlib import Path
from decimal import Decimal
import numpy as np
from sklearn.preprocessing import StandardScaler
from scipy.optimize import minimize
from scipy.special import expit
import sys,hashlib,json

D=86400
def utc(y):return int(np.datetime64(f"{y}-01-01","s").astype(int))
C={}; hashes={}
for p,ys in [(sys.argv[1],[2015,2016]),(sys.argv[2],[2018,2019]),(sys.argv[3],[2020,2021])]:
    for yr in ys:
        data=(Path(p)/(str(yr)+".json")).read_bytes();hashes[yr]=hashlib.sha256(data).hexdigest()
        x=json.loads(data)["data"];assert x["pair"]=="BTC/USD"
        rr=[r for r in x["ohlc"] if utc(yr)<=int(r["timestamp"])<utc(yr+1)]
        assert [int(r["timestamp"]) for r in rr]==list(range(utc(yr),utc(yr+1),D))
        for r in rr:
            t=int(r["timestamp"]);o,h,l,c=[Decimal(str(r[z])) for z in ("open","high","low","close")]
            assert t not in C and all(j.is_finite() for j in (o,h,l,c)) and 0<l<=min(o,c)<=max(o,c)<=h
            C[t]=(o,h,l,c)
with np.load(sys.argv[4],allow_pickle=False) as z:
    dig=hashlib.sha256()
    for k in z.files:dig.update(k.encode());dig.update(z[k].tobytes())
    assert dig.hexdigest()=="9b43ac67c01ec84a4d53fdd4f680b07df83ead3fe0014b1d3eb5f09295ceb7a0"
    assert z["t"].max()<utc(2022)
    bank={int(t):(bool(y),bool(p>a)) for t,y,p,a in zip(z["t"],z["y"],z["additive"],z["prior"])}
def features(t):
    o,h,l,c=map(float,C[t-2*D])
    return [np.log(c/o),np.log(h/l),(c-l)/(h-l) if h>l else .5]
def lab(t):return C[t-D][3]>C[t-2*D][3]
T0=np.arange(utc(2015)+2*D,utc(2017),D)[-700:]
T1=np.arange(utc(2018)+2*D,utc(2020),D)[-700:]
dev=np.arange(utc(2020),utc(2022),D)
assert len(T0)==len(T1)==700 and len(dev)==731
assert all(lab(t)==bank[t][0] for t in np.r_[T1,dev])
X=np.array([features(t) for t in dev]); q=np.array([lab(t) for t in dev])
P={"TWIN":np.array([bank[t][1] for t in dev]),"persistence":np.array([lab(t-D) for t in dev])}
def fit(ts):
    Z=np.array([features(t) for t in ts]); y=np.array([lab(t) for t in ts])
    sc=StandardScaler().fit(Z);Z=sc.transform(Z);V=sc.transform(X)
    Z=np.c_[np.ones(len(Z)),Z];V=np.c_[np.ones(len(V)),V]
    def loss(w):
        s=Z@w
        return (np.mean(np.logaddexp(0,s)-y*s)+.0015*(w[1:]@w[1:]),Z.T@(expit(s)-y)/len(y)+.003*np.r_[0,w[1:]])
    opt=minimize(loss,np.zeros(Z.shape[1]),method="L-BFGS-B",jac=True,options={"ftol":1e-12})
    assert opt.success;return V@opt.x>0
for k,t in [("ancien",T0),("recent",T1),("combine",np.r_[T0,T1])]:P[k]=fit(t)
def ba(c,y):
    return .5*((c*y).sum(axis=-1)/y.sum(axis=-1)+(c*~y).sum(axis=-1)/(~y).sum(axis=-1))
def metrics(mask):
    y=q[mask];n=len(y);rng=np.random.default_rng(12192)
    I=((rng.integers(n,size=(2000,(n+6)//7,1))+np.arange(7))%n).reshape(2000,-1)[:,:n]
    def cmp(a,b):
        x=P[a][mask]==y;z=P[b][mask]==y
        return {"repairs":int((x&~z).sum()),"harms":int((z&~x).sum()),"lower95_pp":float(100*np.quantile(ba(x[I],y[I])-ba(z[I],y[I]),.05))}
    return {"n":n,"up":int(y.sum()),"ba_pct":{k:float(100*ba(p[mask]==y,y)) for k,p in P.items()},
            "against_TWIN":{k:cmp(k,"TWIN") for k in P if k!="TWIN"},"combine_vs_separate":{k:cmp("combine",k) for k in ("ancien","recent")}}
res={"hashes":hashes,"bank":dig.hexdigest(),"n_train":[len(T0),len(T1),len(T0)+len(T1)],"all":metrics(np.ones(len(q),bool)),
     "2020":metrics(dev<utc(2021)),"2021":metrics(dev>=utc(2021))}
print(json.dumps(res,indent=2))
