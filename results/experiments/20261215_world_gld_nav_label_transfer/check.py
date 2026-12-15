from pathlib import Path
import sys,hashlib,json
from datetime import datetime,date
import numpy as np
from openpyxl import load_workbook
from scipy.special import expit
from scipy.optimize import minimize
a,j=map(Path,sys.argv[1:3])
pins=("5d465c2c13ca78a6e90651e5a8d4e5dd55ab34079616ac72b6d0fab359e566a1","54664782832f03ee3e2160f43a8b715742c8da73a7caed407bd4b9c714461d32")
assert tuple(hashlib.sha256(z.read_bytes()).hexdigest() for z in (a,j))==pins
G=dict(json.loads(j.read_bytes()));D=sorted(G);t=np.array(D,dtype='datetime64[D]');delta=np.diff(t).astype(int)
assert len(D)==4309 and max(D)<'2022-01-01'
NAV={}
with a.open('rb') as f:
    s=load_workbook(f,read_only=True,data_only=True)['US GLD Historical Archive']
    rr=s.iter_rows(values_only=True)
    h=next(rr)
    assert h[0]=='Date' and h[1]=='Closing Price' and h[3]=='NAV/Share at 10:30am NYT'
    for row in rr:
        dt=row[0]
        if isinstance(dt,str):
            try:dt=datetime.strptime(dt,'%d-%b-%Y').date()
            except ValueError:continue
        if isinstance(dt,datetime):dt=dt.date()
        if not isinstance(dt,date) or dt.year>=2022:continue
        k=dt.isoformat()
        if k not in G:continue
        assert k not in NAV and abs(G[k]-float(row[1]))<=.005
        v=row[3]
        if v is not None and np.isfinite(float(v)) and float(v)>0:NAV[k]=float(v)
X=np.log([G[d] for d in D])
i=np.arange(11,len(D)-1);i=i[np.all(delta[i[:,None]-np.arange(11,0,-1)]<=5,axis=1)]
F=np.c_[X[i]-X[i-1],X[i]-X[i-3],X[i]-X[i-10],abs(np.diff(X[i[:,None]-np.arange(10,-1,-1)],axis=1)).sum(1)]
out={}
for yr in (2020,2021):
    lo,hi=np.datetime64(str(yr)),np.datetime64(str(yr+1))
    first=int(np.searchsorted(t,lo));m=(t[i+1]>=lo)&(t[i+1]<hi)
    eligible=np.flatnonzero(i+1<first-20)
    eligible=np.array([k for k in eligible if all(D[i[k]+z] in NAV for z in (-1,0,1))])
    assert not np.any(m[eligible])
    own=i[eligible]
    Yn=np.array([NAV[D[k+1]]>NAV[D[k]] for k in own])
    Yl=np.array([NAV[D[k]]>NAV[D[k-1]] for k in own])
    Y=X[own+1]>X[own]
    y=X[i[m]+1]>X[i[m]]
    mu=F[eligible].mean(0);sd=np.maximum(F[eligible].std(0),1e-12)
    Z=np.c_[np.ones(len(F)),(F-mu)/sd];A=Z[eligible]
    def fit(b):
        w=np.where(b,.5/b.mean(),.5/(1-b.mean()))
        def loss(c):
            z=A@c;c0=c.copy();c0[0]=0
            return np.mean(w*(np.logaddexp(0,z)-b*z))+.03*(c0@c0),A.T@(w*(expit(z)-b))/len(A)+.06*c0
        q=minimize(loss,np.zeros(A.shape[1]),method='BFGS',jac=True,tol=1e-8)
        assert q.success or np.linalg.norm(q.jac)<1e-6
        return expit(Z[m]@q.x)
    P=dict(native=fit(Y),nav=fit(Yn),nav_lag=fit(Yl))
    _,g=np.unique(t[i[m]+1].astype('datetime64[M]'),return_inverse=True)
    N=np.c_[np.bincount(g,weights=y),np.bincount(g,weights=~y)]
    J=np.random.default_rng(20261215).integers(len(N),size=(1200,len(N)));Q=N[J].sum(1)
    B=(P['native']>.5)==y
    def score(p):
        h=(p>.5)==y;d=h.astype(int)-B.astype(int)
        W=np.c_[np.bincount(g,weights=d*y),np.bincount(g,weights=d*~y)]
        return dict(ba=float((h[y].mean()+h[~y].mean())/2),brier=float(np.square(p-y).mean()),repair=int(sum(h&~B)),harm=int(sum(~h&B)),ci_native=np.quantile(100*(W[J].sum(1)/Q).mean(1),[.025,.975]).tolist())
    out[yr]=dict(n=int(sum(m)),eligible=len(eligible),mismatch_nav=int(sum(Y!=Yn)),mismatch_lag=int(sum(Y!=Yl)),score={k:score(v) for k,v in P.items()})
print(json.dumps(dict(pins=pins,overlap=len(NAV),results=out),indent=2))
