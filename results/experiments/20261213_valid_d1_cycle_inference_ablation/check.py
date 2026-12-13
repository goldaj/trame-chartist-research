import hashlib, json, runpy, sys
from pathlib import Path
import numpy as np
pth=Path(sys.argv[1])
assert hashlib.sha256(pth.read_bytes()).hexdigest()==sys.argv[2]
r=runpy.run_path(str(pth))
t,y,prior,pred,when,X,ridge=[r[k] for k in ('t','y','s','pred','when','X','ridge')]
Y=r['x'][r['i']+1,-1]>r['x'][r['i'],-1]
assert np.array_equal(Y[when>=1483228800],y)
A=X['cycle']
all_real=[]; all_masked=[]
for year in range(2017,2022):
    a,b=[int(np.datetime64(str(v),'s').astype(int)) for v in (year,year+1)]
    tr=when<a-20*86400
    ev=(when>=a)&(when<b)
    orig=A[ev]; masked=orig.copy()
    masked[:,-1]=A[tr,-1].mean()
    q=ridge(A[tr],np.r_[orig,masked],Y[tr])
    qr,qm=np.split(q,2)
    all_real.append(qr);all_masked.append(qm)
rr=np.concatenate(all_real)
qm=np.concatenate(all_masked)
assert np.allclose(rr,pred['cycle'],atol=1e-13,rtol=0) and np.array_equal(rr>prior,pred['cycle']>prior)
weight=np.where(y,.5/y.sum(),.5/(~y).sum())
aligned={name:p>prior for name,p in [('full',rr),('masked',qm),('reduced',pred['base']),('twin',pred['twin'])]}
_,g=np.unique((t-86400).astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
rng=np.random.default_rng(20261213); ix=rng.integers(g.max()+1,size=(2000,g.max()+1))
den=np.array([np.bincount(g,weights=(y==k))[ix].sum(axis=1) for k in (0,1)])
assert np.all(den)
def contrast(a,b):
    ca,cb=aligned[a],aligned[b]
    d=(ca==y).astype(int)-(cb==y)
    v=np.array([np.bincount(g,weights=(y==k)*d)[ix].sum(axis=1) for k in (0,1)])
    return dict(correct=int((d==1).sum()),harm=int((d==-1).sum()),points=float(100*sum(weight*d)),
                ci=(100*np.quantile((v/den).mean(axis=0),[.025,.975])).tolist())
print(json.dumps(dict(BA={k:float(100*np.sum(weight*(v==y))) for k,v in aligned.items()},
    contrasts={a+'_'+b:contrast(a,b) for a,b in [('full','masked'),('masked','reduced'),('reduced','twin')]}),indent=2))
