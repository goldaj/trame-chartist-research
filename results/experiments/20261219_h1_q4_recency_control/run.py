from decimal import Decimal
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
from scipy.special import expit
from sklearn.preprocessing import StandardScaler
import hashlib,json,sys
h=3600
def dt(s):return int(np.datetime64(s,"s").astype(int))
C={}; hashes={}
for m in range(1,13):
    k=f"2018-{m:02}"
    x=(Path(sys.argv[1 if m<=6 else 2 if m<=9 else 3])/(k+".json")).read_bytes()
    hashes[k]=hashlib.sha256(x).hexdigest()
    d=json.loads(x)["data"];assert d["pair"]=="BTC/USD"
    assert [int(r["timestamp"]) for r in d["ohlc"]]==list(range(dt(k),(dt("2019-01") if m==12 else dt(f"2018-{m+1:02}")),h))
    for r in d["ohlc"]:
        t=int(r["timestamp"])+h;c=Decimal(r["close"])
        assert c.is_finite() and c>0 and t not in C;C[t]=c
bank=Path(sys.argv[4]); bh=hashlib.sha256(bank.read_bytes()).hexdigest()
assert bh=="a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01"
with np.load(bank,allow_pickle=False) as z:
    t=z["t"];assert t.max()<dt("2022-01-01")
    bank={int(v):bool(y) for v,y in zip(t,z["y"]) if dt("2018-01")<v<dt("2019-01")}
def dataset(q):
    low=dt(f"2018-{1+q*3:02}"); hi=dt("2019-01") if q==3 else dt(f"2018-{4+q*3:02}")
    V=[];Y=[]
    for t in range(low+14*h,hi,h):
        y=C[t]>C[t-h]
        assert bank[t]==y
        r=np.diff(np.log([float(C[t-j*h]) for j in range(13,0,-1)]))
        assert len(r)==12
        V.append(np.r_[np.quantile(r,[0,.25,.5,.75,1]),r[-1],r@r]);Y.append(y)
    return np.array(V),np.array(Y,dtype=bool)
A,a=dataset(0);B,b=dataset(1); F,f=dataset(2); X,y=dataset(3)
A,a=A[-2100:],a[-2100:];B,b=B[-2100:],b[-2100:]
F,f=F[-2100:],f[-2100:];assert len(A)==len(B)==len(F)==2100
def fit(Z,q):
    sc=StandardScaler().fit(Z)
    W=np.c_[np.ones(len(Z)),sc.transform(Z)]
    V=np.c_[np.ones(len(X)),sc.transform(X)]
    def f(w):
        s=W@w
        return (np.mean(np.logaddexp(0,s)-q*s)+.0015*(w[1:]@w[1:]),W.T@(expit(s)-q)/len(q)+.003*np.r_[0,w[1:]])
    opt=minimize(f,np.zeros(W.shape[1]),method="L-BFGS-B",jac=True,options={"ftol":1e-12})
    assert opt.success;return V@opt.x>0
P={"T1":fit(A,a),"T2":fit(B,b),"T3":fit(F,f),"old":fit(np.r_[A,B],np.r_[a,b]),"recent":fit(np.r_[B,F],np.r_[b,f]),"combined":fit(np.r_[A,B,F],np.r_[a,b,f])}
def ba(c,y):
    return .5*((c*y).sum(axis=-1)/y.sum(axis=-1)+(c*~y).sum(axis=-1)/(~y).sum(axis=-1))
rng=np.random.default_rng(12197);n=len(y)
I=((rng.integers(n,size=(2000,(n+167)//168,1))+np.arange(168))%n).reshape(2000,-1)[:,:n]
def cmp(name):
    x=P["combined"]==y;z=P[name]==y
    return {"repairs":int((x&~z).sum()),"harms":int((z&~x).sum()),"lower95_pp":float(100*np.quantile(ba(x[I],y[I])-ba(z[I],y[I]),.05))}
out={"hashes":hashes,"bank":bh,"n_dev":n,"n_up_dev":int(y.sum()),"n_old":len(a)+len(b),"n_recent":len(b)+len(f),"n_long":len(a)+len(b)+len(f),
     "ba_pct":{k:float(100*ba(p==y,y)) for k,p in P.items()},"against_old":cmp("old"),"against_recent":cmp("recent")}
print(json.dumps(out,indent=2))