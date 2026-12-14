from datetime import datetime,timezone
from hashlib import sha256
from pathlib import Path
from collections import defaultdict
import numpy as np,json,sys
def run(p):
    assert sha256(p.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
    with np.load(p,allow_pickle=False) as g:
        t=g['t'];y=g['y'].astype(bool);p0=g['additive'];prior=g['prior']
    assert len(t)==1826 and (t%86400==0).all() and np.all(np.diff(t)>0)
    Y=[datetime.fromtimestamp(int(x-86400),tz=timezone.utc) for x in t]
    assert all(2016<=x.year<=2021 for x in Y) and t.max()<1640995200
    q=p0>prior;gap=np.abs(p0-prior);err=q!=y
    weights=np.where(y,.5/y.sum(),.5/(~y).sum())
    base=weights[~err].sum();rng=np.random.default_rng(20261214)
    groups=defaultdict(list)
    for i,x in enumerate(Y):groups[(x.year,x.month,bool(q[i]))].append(i)
    YY=np.array([i.year for i in Y])
    def info(z):
        e=z&err
        return dict(n=int(z.sum()),errors=int(e.sum()),by_class=[int((e&~y).sum()),int((e&y).sum())],weighted_errors=float(weights[e].sum()))
    out=dict(n=len(y),ba=float(base),needed_points=float(.6-base),arms={})
    for k in (.01,.02,.05):
        z=gap<=k;V=[]
        for _ in range(100):
            I=[]
            for g in groups.values():
                I.extend(rng.choice(g,int(z[g].sum()),replace=False))
            ii=np.asarray(I,dtype=int);assert len(ii)==z.sum()
            V.append(float(weights[ii][err[ii]].sum()))
        e=z&err
        out['arms'][str(k)]=dict(total=info(z),annual={str(j):info(z&(YY==j)) for j in sorted(set(YY))},
                 perfect=float(base+weights[e].sum()),outside_mask_weight=float(weights[~z&err].sum()),
                 fraction_of_errors_that_must_be_fixed=float((.6-base)/weights[e].sum()) if e.any() else None,
                 placebo_error_weight_q=np.quantile(V,[.025,.5,.975]).tolist())
    return out
if __name__=='__main__':print(json.dumps(run(Path(sys.argv[1])),indent=2))
