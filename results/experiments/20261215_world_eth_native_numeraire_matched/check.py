from pathlib import Path
import hashlib,json,sys
import numpy as np
from scipy.special import expit
from scipy.optimize import minimize
B,U=map(Path,sys.argv[1:3])
H=86400
pins={
 "ETHBTC":{2018:"7c12a0cdb2455d8168cfa8f5544184b4fe3d09af573877a978c94fec3a4781a5",2019:"6e392075683f2a11ccec009f9cf3c7a823dbb30927ed24dc75e11b8f25f9b01a",2020:"19e6281284fb3ed6473440e18a028c181f3fde741e86b1ab7f6c9be39ba31082",2021:"800e6bde1192e037401775cfdc09b8d24a7a561670fcbdc6cfbab9c9c2642a79"},
 "ETHUSD":{2018:"2aa1f38e2566710a5e97f59df331fd7b1f00d55f59c422cc933b274abe3261e4",2019:"f4ada6dd9ca7b847d8b04ce91bb732572aef10b8bd14974fd3264ca7622488f2",2020:"08e90be96bc438f634979f93f6276078189d080108ab60b11a75519d65cb7014",2021:"7fd57a7236dda65f3d269c718cccd1158f97e48cf2b05efa5468e3c4aa77460c"}}
def time(s):return int(np.datetime64(s,"s").astype(int))
D={}
for name,root,pattern,symbol in [("ETHBTC",B,"ethbtc-ohlc-","ETH/BTC"),("ETHUSD",U,"ethusd-","ETH/USD")]:
    d={};seen=set()
    for yr,h in pins[name].items():
        f=root/f"{pattern}{yr}.json";b=f.read_bytes();assert hashlib.sha256(b).hexdigest()==h
        rows=json.loads(b)["data"];assert rows.get("market",rows.get("pair"))==symbol
        for r in rows["ohlc"]:
            u=int(r["timestamp"])
            assert u not in seen and time(str(yr))<=u<time(str(yr+1)) and u%H==0
            seen.add(u)
            k=u+H
            if k>=time("2022"):continue
            v=float(r["close"]);assert np.isfinite(v) and v>0
            d[k]=v
    D[name]=d
t=np.array(sorted(set(D["ETHUSD"])&set(D["ETHBTC"])))
j=np.arange(10,len(t)-1);j=j[np.all(np.diff(t)[j[:,None]-np.arange(10,-1,-1)]==H,axis=1)]
o=t[j];T=t[j+1];assert np.all(T==o+H) and np.max(T)<time("2022")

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
def fit(F,tr,Y):
    s=F[tr].std(0);s[s==0]=1
    k=np.c_[np.ones(len(F)),(F-F[tr].mean(0))/s]
    x=k[tr];y=Y[tr];w=np.where(y,.5/y.mean(),.5/(~y).mean())
    def f(c):
        r=x@c;v=c.copy();v[0]=0
        return float(np.mean(w*(np.logaddexp(0,r)-y*r))+.03*(v@v)),x.T@(w*(expit(r)-y))/len(y)+.06*v
    z=minimize(f,np.zeros(k.shape[1]),method="BFGS",jac=True,tol=1e-8)
    assert z.success or np.linalg.norm(z.jac)<1e-6
    return expit(k@z.x)
OUT={};N={}
for label,tr in [("long",T<time("2020")),("short",(T>=time("2019"))&(T<time("2020")))]:
    HOLD={};OUT[label]={};N[label]=int(sum(tr))
    for k,d in D.items():
        r=np.diff(np.log([d[z] for z in t]));R=r[j[:,None]-np.arange(10,0,-1)];Y=r[j]>0
        A=np.c_[R[:,-1],R[:,-3:].sum(1),R.sum(1),R.std(1)]
        V=R[:,-8:];W=np.sign(V).astype(int)*(1+(np.abs(V)>np.median(np.abs(V[tr]))))
        F=np.array([word(v) for v in W.tolist()])
        HOLD[k]=(Y,{k:fit(v,tr,Y) for k,v in dict(returns=A,strict=np.c_[A,F[:,0]],free=np.c_[A,F[:,1]]).items()})
    for yr in (2020,2021):
        m=(T>=time(str(yr)))&(T<time(str(yr+1)))
        _,g=np.unique(o[m]//(7*86400),return_inverse=True)
        rng=np.random.default_rng(20261215);ix=rng.integers(g.max()+1,size=(2000,g.max()+1))
        O={};S={}
        for name,(Y,P) in HOLD.items():
            y=Y[m];base=(P["returns"][m]>.5)==y
            D0=np.c_[np.bincount(g,weights=y),np.bincount(g,weights=~y)]
            z=D0[ix].sum(1);Q={}
            for k,V in P.items():
                w=V[m];h=(w>.5)==y;v=h.astype(int)-base.astype(int)
                N0=np.c_[np.bincount(g,weights=v*y),np.bincount(g,weights=v*~y)]
                d=100*(N0[ix].sum(1)/z).mean(1)
                Q[k]=dict(ba=float((h[y].mean()+h[~y].mean())/2),brier=float(np.square(w-y).mean()),
                          repairs=int(sum(h&~base)),harms=int(sum(~h&base)),ci_pp=np.quantile(d,[.025,.975]).tolist())
                if k=="strict":S[name]=d
            O[name]=Q
        OUT[label][yr]=dict(n=int(sum(m)),same_label=int(sum(HOLD["ETHUSD"][0][m]==HOLD["ETHBTC"][0][m])),
          ci_gain_diff_usd_minus_btc_pp=np.quantile(S["ETHUSD"]-S["ETHBTC"],[.025,.975]).tolist(),scores=O)
print(json.dumps(dict(n_closes=len(t),n_train=N,pins=pins,results=OUT),indent=2))
