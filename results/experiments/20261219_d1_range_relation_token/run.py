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
for p,ys in [(sys.argv[1],[2015,2016]),(sys.argv[2],[2017,2018,2019]),(sys.argv[3],[2020,2021])]:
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
def relation(l,h,L,H):
    if (l,h)==(L,H):k=4
    elif L<=l<=h<=H:k=0
    elif l<=L<=H<=h:k=1
    elif l>L and h>H:k=2
    else:
        assert l<L and h<H;k=3
    width=max(H,h)-min(L,l)
    return [*(float(k==z) for z in range(4)),float(max(0,min(h,H)-max(l,L))/width) if width else 1.]
for l,h,L,H,k in [(1,2,0,3,0),(0,3,1,2,1),(3,5,0,2,2),(0,2,3,5,3),(0,2,0,2,4),(1,3,1,2,1)]:
    v=relation(l,h,L,H)
    assert sum(v[:4])==float(k!=4) and (k==4 or v[k]==1)
    w=relation(L,H,l,h)
    assert np.allclose(v,relation(10+2*l,10+2*h,10+2*L,10+2*H)) and v[-1]==w[-1] and v[:4]==[w[1],w[0],w[3],w[2]]
def chart(t):
    o,h,l,c=map(float,C[t]);return [np.log(c/o),np.log(h/l),(c-l)/(h-l) if h>l else .5]
def feat(t):
    a=t-2*D;b=t-3*D;assert a+D==t-D and t-D<t
    def rel(k):
        _,hi,lo,_=C[a-k*D];_,Hi,Lo,_=C[b-k*D]
        return relation(lo,hi,Lo,Hi)
    return [*chart(a),*chart(b),np.log(float(C[a][3]/C[b][3]))],rel(0),rel(7)
def lab(t):return C[t-D][3]>C[t-2*D][3]
T0=np.arange(utc(2015)+10*D,utc(2017),D)
T1=np.arange(utc(2017),utc(2019),D)
T2=np.arange(utc(2020),utc(2022),D)
T=np.r_[T0,T1,T2]
assert all(all(t-j*D in C for j in (1,2,3,9,10)) for t in T)
assert all(lab(t)==bank[t][0] for t in np.r_[T1,T2])
base,real,stale=(np.array(a) for a in zip(*(feat(t) for t in T))); q=np.array([lab(t) for t in T]); tr=T<utc(2017)
pred={"persistance":np.array([lab(t-D) for t in T])}
for k,G in [("base",base),("relation",np.c_[base,real]),("retard",np.c_[base,stale])]:
    Z=StandardScaler().fit(G[tr]).transform(G);Z=np.c_[np.ones(len(Z)),Z];W=Z[tr];y=q[tr]
    def loss(w):
        s=W@w
        return (np.mean(np.logaddexp(0,s)-y*s)+.0015*(w[1:]@w[1:]),W.T@(expit(s)-y)/len(y)+.003*np.r_[0,w[1:]])
    m=minimize(loss,np.zeros(W.shape[1]),method="L-BFGS-B",jac=True,options={"ftol":1e-12});assert m.success
    pred[k]=Z@m.x>0
def ba(c,y):
    return .5*((c*y).sum(axis=-1)/y.sum(axis=-1)+(c*~y).sum(axis=-1)/(~y).sum(axis=-1))
def metrics(mask,twin):
    y=q[mask];n=len(y);rng=np.random.default_rng(12194)
    I=((rng.integers(n,size=(2000,(n+6)//7,1))+np.arange(7))%n).reshape(2000,-1)[:,:n]
    p={k:a[mask] for k,a in pred.items()}
    if twin:p["TWIN"]=np.array([bank[t][1] for t in T[mask]])
    x=p["relation"]==y
    comp={}
    for k,b in p.items():
        if k=="relation":continue
        z=b==y
        comp[k]={"repairs":int((x&~z).sum()),"harms":int((z&~x).sum()),"lower95_pp":float(100*np.quantile(ba(x[I],y[I])-ba(z[I],y[I]),.05))}
    return {"n":n,"up":int(y.sum()),"ba_pct":{k:float(100*ba(b==y,y)) for k,b in p.items()},"against":comp}
print(json.dumps({"hashes":hashes,"bank":dig.hexdigest(),"n_fit":int(tr.sum()),
 "early":metrics((T>=utc(2017))&(T<utc(2019)),False),"late":metrics(T>=utc(2020),True)},indent=2))
