from decimal import Decimal
from pathlib import Path
import numpy as np
from sklearn.preprocessing import StandardScaler
from scipy.optimize import minimize
from scipy.special import expit
import hashlib,json,sys
def dt(s):return int(np.datetime64(s,"s").astype(int))
h=3600
def sgn(a,b):return int(a>b)-int(a<b)
def agree(a,b):return a if a==b else 0
for a,b,c,d,k in [(2,1,7,5,1),(3,4,0,1,-1),(0,1,4,3,0),(2,2,7,7,0),(2,2,5,1,0)]:
    assert agree(sgn(a,b),sgn(c,d))==agree(sgn(13*a,13*b),sgn(3*c,3*d))==k
hashes={}
def source(folder,pair):
    C={};hashes[pair]={}
    for m in range(1,7):
        k=f"2018-{m:02}"
        raw=(Path(folder)/(k+".json")).read_bytes();hashes[pair][k]=hashlib.sha256(raw).hexdigest()
        x=json.loads(raw)["data"];assert x["pair"]==pair
        assert [int(r["timestamp"]) for r in x["ohlc"]]==list(range(dt(k),dt(f"2018-{m+1:02}"),h))
        for r in x["ohlc"]:
            t=int(r["timestamp"])+h;c=Decimal(r["close"])
            assert c.is_finite() and c>0 and t not in C;C[t]=c
    return C
D=source(sys.argv[1],"BTC/USD");E=source(sys.argv[2],"BTC/EUR");assert D.keys()==E.keys()
p=Path(sys.argv[3]);digest=hashlib.sha256(p.read_bytes()).hexdigest()
assert digest=="a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01"
with np.load(p,allow_pickle=False) as z:
    t=z["t"];assert t.max()<dt("2022")
    bank={int(t):bool(y) for t,y in zip(t,z["y"]) if dt("2018-01")<t<dt("2018-07")}
T=np.array([i for k,b in [("2018-01","2018-04"),("2018-04","2018-07")] for i in range(dt(k)+32*h,dt(b),h)])
X=[];W=[];Z=[];P=[];Y=[]
for t in T:
    o=t-h;p0=o-24*h
    assert p0<o<t and all(o-k*h in D and p0-k*h in E for k in (0,1,3,6))
    v=np.diff(np.log([float(D[o-j*h]) for j in range(12,-1,-1)]))
    R=[];real=[];late=[]
    for k in (1,3,6):
        a,b=D[o],D[o-k*h]; R.append(np.log(float(a/b)))
        real.append(agree(sgn(a,b),sgn(E[o],E[o-k*h])))
        late.append(agree(sgn(a,b),sgn(E[p0],E[p0-k*h])))
    X.append(np.r_[np.quantile(v,[0,.25,.5,.75,1]),v@v,R])
    W.append(real);Z.append(late);P.append(D[o]>D[o-h])
    y=D[t]>D[o];assert y==bank[t];Y.append(y)
X=np.array(X);W=np.array(W);Z=np.array(Z);Y=np.array(Y,dtype=bool);P=np.array(P,dtype=bool)
tr=T<dt("2018-04");dv=~tr
def fit(G):
    sc=StandardScaler().fit(G[tr]);V=sc.transform(G);V=np.c_[np.ones(len(V)),V];A=V[tr]; q=Y[tr]
    def loss(w):
        s=A@w
        return (np.mean(np.logaddexp(0,s)-q*s)+.0015*(w[1:]@w[1:]),A.T@(expit(s)-q)/len(q)+.003*np.r_[0,w[1:]])
    m=minimize(loss,np.zeros(A.shape[1]),method="L-BFGS-B",jac=True,options={"ftol":1e-12});assert m.success
    return V[dv]@m.x>0
q=Y[dv]; n=len(q)
pred={"persistance":P[dv],"USD":fit(X),"accord":fit(np.c_[X,W]),"retard24":fit(np.c_[X,Z])}
def ba(c,y):
    return .5*((c*y).sum(axis=-1)/y.sum(axis=-1)+(c*~y).sum(axis=-1)/(~y).sum(axis=-1))
rng=np.random.default_rng(12195)
I=((rng.integers(n,size=(2000,(n+23)//24,1))+np.arange(24))%n).reshape(2000,-1)[:,:n]
def cmp(k):
    x=pred["accord"]==q;b=pred[k]==q
    return {"repairs":int((x&~b).sum()),"harms":int((b&~x).sum()),"lower95_pp":float(100*np.quantile(ba(x[I],q[I])-ba(b[I],q[I]),.05))}
print(json.dumps({"hashes":hashes,"bank":digest,"n_fit":int(tr.sum()),"n_dev":n,"up_dev":int(q.sum()),
 "nonzero_test_by_horizon":[int(v) for v in (W[dv]!=0).sum(axis=0)],"ba_pct":{k:float(100*ba(p==q,q)) for k,p in pred.items()},
 "against":{k:cmp(k) for k in ("USD","retard24","persistance")}},indent=2))
