from datetime import datetime,timezone
from hashlib import sha256
from pathlib import Path
from collections import defaultdict
import numpy as np,json,sys
def run(p):
    assert sha256(p.read_bytes()).hexdigest()=="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
    with np.load(p,allow_pickle=False) as g:
        t=g['t'];y=g['y'].astype(bool);p0=g['cut'];prior=g['prior']
    assert len(t)==43800 and (t%3600==0).all() and np.all(np.diff(t)>0) and t.max()<1640995200
    q=p0>prior;gap=np.abs(p0-prior);err=q!=y
    w=np.where(y,.5/y.sum(),.5/(~y).sum());base=w[~err].sum();gain=.6-base
    R=np.random.default_rng(20261214)
    groups=defaultdict(list)
    for i,k in enumerate(t):
        s=datetime.fromtimestamp(int(k-3600),tz=timezone.utc)
        groups[(s.year,s.month,s.hour,bool(q[i]))].append(i)
    groups=[np.asarray(j) for j in groups.values()]
    output=dict(benchmark=len(t),cut=float(base),gain=float(gain),flips={},bands={})
    for a in (.05,.10,.20):
        output['flips'][str(a)]=dict(min_weighted_precision=float(.5+gain/(2*a)),min_good_weight=float((a+gain)/2))
    for k in (.01,.02,.05):
        m=gap<=k;wband=float(w[m].sum());error=float(w[m&err].sum());pbo=[]
        for _ in range(100):
            I=np.concatenate([R.choice(g,n,replace=False) for g in groups if (n:=int(m[g].sum()))>0])
            assert len(I)==m.sum()
            pbo.append(float(w[I][err[I]].sum()))
        output['bands'][str(k)]=dict(n=int(m.sum()),errors=int((m&err).sum()),weighted_mask=wband,weighted_errors=error,
                                    placebo_q=np.quantile(pbo,[.025,.5,.975]).tolist(),upper_perfect=float(base+error),
                                    optimistic_feasibility={str(a):bool(a<=wband and max(0,a-(wband-error))<=min(a,error) and ((a+gain)/2)<=min(a,error)) for a in (.05,.10,.20)})
    return output
if __name__=='__main__':print(json.dumps(run(Path(sys.argv[1])),indent=2))
