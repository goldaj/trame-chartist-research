from pathlib import Path
import csv,hashlib,io,json,sys,zipfile
import numpy as np
from scipy.special import expit
from scipy.optimize import minimize
root=Path(sys.argv[1])
H=3600; CUT=1609459200;END=1640995200
D={};pins={};rejected=0
for yr in (2020,2021):
 for m in range(1,13):
    p=root/f"ETHBTC-1h-{yr}-{m:02d}.zip"
    b=p.read_bytes()
    h=Path(str(p)+".CHECKSUM").read_text().split()[0].lower()
    assert hashlib.sha256(b).hexdigest()==h
    pins[p.name]=h
    with zipfile.ZipFile(io.BytesIO(b)) as z:
        names=[k for k in z.namelist() if k.endswith(".csv")];assert len(names)==1
        for r in csv.reader(io.StringIO(z.read(names[0]).decode())):
            if r[0] in ("open_time","Open time"):continue
            u=int(r[0]);e=int(r[6]);c=float(r[4])
            if u%(H*1000)!=0 or e-u!=H*1000-1 or c<=0:
                rejected+=1;continue
            k=(e+1)//1000
            if k>=END:continue
            assert k not in D
            D[k]=c
t=np.array(sorted(D));r=np.diff(np.log([D[i] for i in t]))
j=np.arange(10,len(t)-1);j=j[np.all(np.diff(t)[j[:,None]-np.arange(10,-1,-1)]==H,axis=1)]
o=t[j];T=t[j+1];R=r[j[:,None]-np.arange(10,0,-1)];Y=r[j]>0
assert np.all(T==o+H) and np.max(T)<END
tr=T<CUT;A=np.c_[R[:,-1],R[:,-3:].sum(1),R.sum(1),R.std(1)]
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
def fit(F):
    s=F[tr].std(0);s[s==0]=1
    k=np.c_[np.ones(len(F)),(F-F[tr].mean(0))/s]
    x=k[tr];y=Y[tr];w=np.where(y,.5/y.mean(),.5/(~y).mean())
    def f(c):
        r=x@c;v=c.copy();v[0]=0
        return float(np.mean(w*(np.logaddexp(0,r)-y*r))+.03*(v@v)),x.T@(w*(expit(r)-y))/len(y)+.06*v
    z=minimize(f,np.zeros(k.shape[1]),method="BFGS",jac=True,tol=1e-8)
    assert z.success or np.linalg.norm(z.jac)<1e-6
    return expit(k@z.x)
V=R[:,-8:];W=np.sign(V).astype(int)*(1+(np.abs(V)>np.median(np.abs(V[tr]))))
F=np.array([word(v) for v in W.tolist()])
P={k:fit(v) for k,v in dict(returns=A,strict=np.c_[A,F[:,0]],free=np.c_[A,F[:,1]]).items()}
P["persistence"]=(R[:,-1]>0).astype(float)
O={}
for lbl,lo,hi in [("S1","2021-01-01","2021-07-01"),("S2","2021-07-01","2022-01-01")]:
    m=(T>=np.datetime64(lo,"s").astype(int))&(T<np.datetime64(hi,"s").astype(int))
    y=Y[m];base=(P["returns"][m]>.5)==y
    _,g=np.unique(o[m]//(7*86400),return_inverse=True)
    D=np.c_[np.bincount(g,weights=y),np.bincount(g,weights=~y)]
    rng=np.random.default_rng(20261215);ix=rng.integers(len(D),size=(2000,len(D)))
    z=D[ix].sum(1);Q={}
    for k,W in P.items():
        w=W[m];h=(w>.5)==y;v=h.astype(int)-base.astype(int)
        N=np.c_[np.bincount(g,weights=v*y),np.bincount(g,weights=v*~y)]
        d=100*(N[ix].sum(1)/z).mean(1)
        Q[k]=dict(ba=float((h[y].mean()+h[~y].mean())/2),brier=float(np.square(w-y).mean()),
                  repairs=int(sum(h&~base)),harms=int(sum(~h&base)),ci_pp=np.quantile(d,[.025,.975]).tolist())
    O[lbl]=dict(n=int(sum(m)),scores=Q)
print(json.dumps(dict(n_closes=len(t),n_rejected=rejected,n_train=int(sum(tr)),pins=pins,results=O),indent=2))
