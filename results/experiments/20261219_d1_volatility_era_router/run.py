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
for p,ys in [(sys.argv[1],[2013,2014]),(sys.argv[2],[2015,2016]),(sys.argv[3],[2017,2018,2019]),(sys.argv[4],[2020,2021])]:
    for yr in ys:
        data=(Path(p)/(str(yr)+".json")).read_bytes();hashes[yr]=hashlib.sha256(data).hexdigest()
        x=json.loads(data)["data"];assert x["pair"]=="BTC/USD"
        rr=[r for r in x["ohlc"] if utc(yr)<=int(r["timestamp"])<utc(yr+1)]
        assert [int(r["timestamp"]) for r in rr]==list(range(utc(yr),utc(yr+1),D))
        for r in rr:
            t=int(r["timestamp"]);o,h,l,c=[Decimal(str(r[z])) for z in ("open","high","low","close")]
            assert t not in C and all(j.is_finite() for j in (o,h,l,c)) and 0<l<=min(o,c)<=max(o,c)<=h
            C[t]=(o,h,l,c)
with np.load(sys.argv[5],allow_pickle=False) as z:
    dig=hashlib.sha256()
    for k in z.files:dig.update(k.encode());dig.update(z[k].tobytes())
    assert dig.hexdigest()=="9b43ac67c01ec84a4d53fdd4f680b07df83ead3fe0014b1d3eb5f09295ceb7a0"
    assert z["t"].max()<utc(2022)
    bank={int(t):(bool(y),bool(p>a)) for t,y,p,a in zip(z["t"],z["y"],z["additive"],z["prior"])}
def features(t):
    o,h,l,c=map(float,C[t-2*D])
    return [np.log(c/o),np.log(h/l),(c-l)/(h-l) if h>l else .5]
def lab(t):return C[t-D][3]>C[t-2*D][3]
def vol(t):
    assert (t-2*D)+D==t-D
    return np.median([features(t-(j*D))[1] for j in range(30)])
T0=np.arange(utc(2013)+31*D,utc(2015),D)[-690:]
T1=np.arange(utc(2015)+31*D,utc(2017),D)[-690:]
A=np.arange(utc(2017),utc(2019),D)
B=np.arange(utc(2020),utc(2022),D)
T=np.r_[A,B];assert len(T0)==len(T1)==690
assert all(lab(t)==bank[t][0] for t in T)
X=np.array([features(t) for t in T]); q=np.array([lab(t) for t in T])
centres=[float(np.median([vol(t) for t in p])) for p in (T0,T1)]
def fit(ts):
    Z=np.array([features(t) for t in ts]); y=np.array([lab(t) for t in ts])
    sc=StandardScaler().fit(Z);Z=sc.transform(Z);V=sc.transform(X)
    Z=np.c_[np.ones(len(Z)),Z];V=np.c_[np.ones(len(V)),V]
    def loss(w):
        s=Z@w
        return (np.mean(np.logaddexp(0,s)-y*s)+.0015*(w[1:]@w[1:]),Z.T@(expit(s)-y)/len(y)+.003*np.r_[0,w[1:]])
    m=minimize(loss,np.zeros(Z.shape[1]),method="L-BFGS-B",jac=True,options={"ftol":1e-12});assert m.success
    return V@m.x
p0,p1=fit(T0),fit(T1)
def route(delay):
    v=np.array([vol(t-delay*D) for t in T])
    return np.abs(v-centres[0])<np.abs(v-centres[1])
r0=route(0);r21=route(21)
P={"ancien":p0>0,"recent":p1>0,"moyenne":.5*(p0+p1)>0,"routeur":np.where(r0,p0,p1)>0,"retard21":np.where(r21,p0,p1)>0}
def ba(c,y):
    return .5*((c*y).sum(axis=-1)/y.sum(axis=-1)+(c*~y).sum(axis=-1)/(~y).sum(axis=-1))
def metrics(mask,twin):
    y=q[mask]; n=len(y); rng=np.random.default_rng(12196)
    I=((rng.integers(n,size=(2000,(n+6)//7,1))+np.arange(7))%n).reshape(2000,-1)[:,:n]
    p={k:a[mask] for k,a in P.items()}
    if twin:p["TWIN"]=np.array([bank[t][1] for t in T[mask]])
    x=p["routeur"]==y; comp={}
    for k,b in p.items():
        if k=="routeur":continue
        z=b==y
        comp[k]={"repairs":int((x&~z).sum()),"harms":int((z&~x).sum()),"lower95_pp":float(100*np.quantile(ba(x[I],y[I])-ba(z[I],y[I]),.05))}
    v=r0[mask]
    return {"n":n,"n_expert_old":int(v.sum()),"n_switches":int(np.count_nonzero(v[1:]!=v[:-1])),"ba_pct":{k:float(100*ba(b==y,y)) for k,b in p.items()},"against":comp}
print(json.dumps({"hashes":hashes,"bank":dig.hexdigest(),"n_fit_each":690,"centres":centres,
                 "early":metrics(T<utc(2019),False),"late":metrics(T>=utc(2020),True)},indent=2))
