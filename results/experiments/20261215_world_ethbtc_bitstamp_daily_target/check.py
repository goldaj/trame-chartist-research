from pathlib import Path
import hashlib,json,sys
import numpy as np
from scipy.special import expit
from scipy.optimize import minimize
root=Path(sys.argv[1]);H=86400
pins={2017:"0b21fe5cc73f8723a5633e8ca5bd6279d1df2504873249c7a16aca7269569f4b",2018:"7c12a0cdb2455d8168cfa8f5544184b4fe3d09af573877a978c94fec3a4781a5",2019:"6e392075683f2a11ccec009f9cf3c7a823dbb30927ed24dc75e11b8f25f9b01a",2020:"19e6281284fb3ed6473440e18a028c181f3fde741e86b1ab7f6c9be39ba31082",2021:"800e6bde1192e037401775cfdc09b8d24a7a561670fcbdc6cfbab9c9c2642a79"}
D={};seen=set();bad=0;dropped=0
def time(s):return int(np.datetime64(s,"s").astype(int))
for yr,h in pins.items():
    f=root/f"ethbtc-ohlc-{yr}.json";b=f.read_bytes();assert hashlib.sha256(b).hexdigest()==h
    rows=json.loads(b)["data"];assert rows.get("market",rows.get("pair"))=="ETH/BTC"
    for r in rows["ohlc"]:
        u=int(r["timestamp"])
        if not time(str(yr))<=u<time(str(yr+1)) or u%H or u in seen:
            if u in seen:D.pop(u+H,None)
            bad+=1;continue
        seen.add(u)
        k=u+H
        if k>=time("2022"):dropped+=1;continue
        c=float(r["close"])
        if not np.isfinite(c) or c<=0:bad+=1;continue
        D[k]=c
t=np.array(sorted(D));r=np.diff(np.log([D[i] for i in t]))
j=np.arange(10,len(t)-1);j=j[np.all(np.diff(t)[j[:,None]-np.arange(10,-1,-1)]==H,axis=1)]
o=t[j];T=t[j+1];R=r[j[:,None]-np.arange(10,0,-1)];Y=r[j]>0
assert np.all(T==o+H) and np.max(T)<time("2022")
A=np.c_[R[:,-1],R[:,-3:].sum(1),R.sum(1),R.std(1)]
def word(w):
    h=0;a=[0];last={0:0};v=[None,None]
    for i,x in enumerate(w,1):
        h+=x;a.append(h)
        if h in last:
            q=[v0-h for v0 in a[last[h]+1:i]]
            if q:
                s=sum(q);g=int(s>0)-int(s<0)
                if v[1] is None:v[1]=g
                if v[0] is None and min(q)<0<max(q):v[0]=g
        last[h]=i
    return [v0 or 0 for v0 in v]
assert word([-1,2,1,-2])[0]==1
assert word([-1,1,1,-1])[0]==0
def fit(F,tr):
    s=F[tr].std(0);s[s==0]=1
    k=np.c_[np.ones(len(F)),(F-F[tr].mean(0))/s]
    x=k[tr];y=Y[tr];w=np.where(y,.5/y.mean(),.5/(~y).mean())
    def f(c):
        r=x@c;v=c.copy();v[0]=0
        return float(np.mean(w*(np.logaddexp(0,r)-y*r))+.03*(v@v)),x.T@(w*(expit(r)-y))/len(y)+.06*v
    z=minimize(f,np.zeros(k.shape[1]),method="BFGS",jac=True,tol=1e-8)
    assert z.success or np.linalg.norm(z.jac)<1e-6
    return expit(k@z.x)
V=R[:,-8:];O={};n={}
for label,tr in [("long",T<time("2020")),("short",(T>=time("2019"))&(T<time("2020")))]:
    W=np.sign(V).astype(int)*(1+(np.abs(V)>np.median(np.abs(V[tr]))))
    F=np.array([word(v) for v in W.tolist()])
    P={k:fit(v,tr) for k,v in dict(returns=A,strict=np.c_[A,F[:,0]],free=np.c_[A,F[:,1]]).items()}
    P["persistence"]=(R[:,-1]>0).astype(float);O[label]={};n[label]=int(sum(tr))
    for yr in (2020,2021):
        m=(T>=time(str(yr)))&(T<time(str(yr+1)))
        y=Y[m];base=(P["returns"][m]>.5)==y
        _,g=np.unique(o[m]//(7*86400),return_inverse=True)
        D0=np.c_[np.bincount(g,weights=y),np.bincount(g,weights=~y)]
        rng=np.random.default_rng(20261215);ix=rng.integers(len(D0),size=(2000,len(D0)))
        z=D0[ix].sum(1);Q={}
        for k,W in P.items():
            w=W[m];h=(w>.5)==y;v=h.astype(int)-base.astype(int)
            N=np.c_[np.bincount(g,weights=v*y),np.bincount(g,weights=v*~y)]
            d=100*(N[ix].sum(1)/z).mean(1)
            Q[k]=dict(ba=float((h[y].mean()+h[~y].mean())/2),brier=float(np.square(w-y).mean()),
                      repairs=int(sum(h&~base)),harms=int(sum(~h&base)),ci_pp=np.quantile(d,[.025,.975]).tolist())
        O[label][yr]=dict(n=int(sum(m)),scores=Q)
print(json.dumps(dict(n_closes=len(t),n_train=n,n_invalid=bad,end_rejected=dropped,pins=pins,results=O),indent=2))
