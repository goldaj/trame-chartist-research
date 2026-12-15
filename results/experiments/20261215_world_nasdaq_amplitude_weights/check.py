from datetime import datetime
import hashlib,json,sys
from pathlib import Path
import numpy as np
from openpyxl import load_workbook
from scipy.stats import rankdata
from sklearn.linear_model import LogisticRegression
p=Path(sys.argv[1])
PIN="8e895553dae7a2c7d0951abbffb50f921b98eeedf1e6766391cba91704d2db3f"
assert hashlib.sha256(p.read_bytes()).hexdigest()==PIN
with p.open("rb") as f:
    w=load_workbook(f,read_only=True,data_only=True)
    stream=w["History"].iter_rows(values_only=True)
    assert next(stream)[:2]==("Trade Date","Index Value")
    raw=[(d,x) for d,x,*rest in stream if isinstance(d,datetime) and d.year<2022]
assert len(raw)==4539 and all(raw[i][0]>raw[i+1][0] for i in range(len(raw)-1))
raw=[(d,x) for d,x in reversed(raw) if x>0]
date=np.asarray([d.date().isoformat() for d,x in raw],dtype='datetime64[D]')
x=np.log([q for d,q in raw]);i=np.arange(7,len(x)-1)
gap=np.diff(date).astype(int);i=i[np.all(gap[i[:,None]-np.arange(7,0,-1)]<=5,axis=1)]
F=np.c_[x[i]-x[i-1],x[i]-x[i-3],x[i]-x[i-7],abs(np.diff(x[i[:,None]-np.arange(7,-1,-1)],axis=1)).sum(1)]
O={}
for yr in (2020,2021):
    a,b=np.datetime64(str(yr)),np.datetime64(str(yr+1))
    first=int(np.searchsorted(date,a));T=i+1<first-20;m=(date[i+1]>=a)&(date[i+1]<b)
    assert not np.any(T&m)
    Y=x[i[T]+1]>x[i[T]];v=abs(x[i[T]+1]-x[i[T]]);L=np.ones(len(Y))
    for z in (False,True):
        k=Y==z; L[k]=.5+(rankdata(v[k])-.5)/sum(k)
        assert abs(L[k].mean()-1)<1e-14
    S=L.copy();g=date[i[T]+1].astype('datetime64[M]');R=np.random.default_rng(20261215)
    for mo in np.unique(g):
        for z in (False,True):
            k=np.flatnonzero((g==mo)&(Y==z));S[k]=R.permutation(L[k])
    f=(F-F[T].mean(0))/np.maximum(F[T].std(0),1e-12)
    W=np.where(Y,.5/Y.mean(),.5/(1-Y.mean()))
    P={k:LogisticRegression(C=.3,solver='lbfgs',max_iter=1000).fit(f[T],Y,sample_weight=W*w).predict_proba(f[m])[:,1]
       for k,w in dict(base=np.ones(len(Y)),large=L,small=2-L,perm=S).items()}
    y=x[i[m]+1]>x[i[m]];q=(P['base']>.5)==y
    _,u=np.unique(date[i[m]+1].astype('datetime64[M]'),return_inverse=True)
    N=np.c_[np.bincount(u,weights=y),np.bincount(u,weights=~y)]
    J=np.random.default_rng(20261215).integers(len(N),size=(1200,len(N)));Q=N[J].sum(1)
    def score(p):
        h=(p>.5)==y;z=h.astype(int)-q.astype(int)
        K=np.c_[np.bincount(u,weights=z*y),np.bincount(u,weights=z*~y)]
        return dict(ba=float((h[y].mean()+h[~y].mean())/2),brier=float(np.square(p-y).mean()),repair=int(sum(h&~q)),harm=int(sum(~h&q)),
                    ci_base=np.quantile(100*(K[J].sum(1)/Q).mean(1),[.025,.975]).tolist())
    O[yr]=dict(train=int(T.sum()),n=int(m.sum()),weights_changed=int(sum(S!=L)),scores={k:score(v) for k,v in P.items()})
print(json.dumps(dict(pin=PIN,valid_rows=len(date),results=O),indent=2))
