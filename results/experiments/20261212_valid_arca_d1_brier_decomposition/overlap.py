import json
from pathlib import Path
import numpy as np

def audit(et,yy,pri,Q,ok):
    y=yy[ok]; d=et[ok]; p=pri[ok]
    q=Q[4][ok]
    _,g=np.unique((d-86400).astype("datetime64[s]").astype("datetime64[M]"),return_inverse=True)
    n=np.bincount(g)
    ids=np.random.default_rng(20261212).integers(len(n),size=(2000,len(n)))
    out={}
    for name,i in [("TWIN",0),("lag",5)]:
        base=Q[i][ok]
        loss=(q-y)**2-(base-y)**2
        swap=(q>p)!=(base>p)
        z=np.bincount(g,weights=loss)
        ci=np.quantile(z[ids].sum(axis=1)/n[ids].sum(axis=1),[.025,.975])
        out[name]=dict(total=float(loss.mean()),CI=ci.tolist(),n=len(y),
           switched=int(swap.sum()),contrib=[float(loss[m].sum()/len(y)) for m in (~swap,swap)],
           conditional=[float(loss[m].mean()) for m in (~swap,swap)])
    print(json.dumps(out))

if __name__=="__main__":
    source=Path('../tmp-d1-paxg-duration/check.py').read_text()
    before='    info=np.array([G[s[i]] for i in k[ok]])'
    assert source.count(before)==1
    source=source.replace(before,"    audit(et,yy,pri,Q,ok)\n"+before)
    exec(compile(source,'check.py','exec'),dict(__name__='__main__',audit=audit))
