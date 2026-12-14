from valid_binary_arrow_market import lookup,load
from pathlib import Path
import numpy as np,sys,json,hashlib
def run(f,cut):
    t,P=load(f,2021)
    o=(t+2)*3600
    assert hashlib.sha256(cut.read_bytes()).hexdigest()=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
    with np.load(cut) as z:
        end=z['t'].astype('int64');p=z['cut']>z['prior'];y=z['y'].astype(bool)
    assert end.max()<1640995200 and len(end)==43800
    I,J,K=np.intersect1d(end-3600,o,return_indices=True)
    P=P[K];C,_,_=lookup()
    v=np.diff(P,prepend=0,axis=1).reshape(-1,5,12)
    z=np.diff(P[:,4::5],prepend=0,axis=1)
    ix=lambda x:(x>0).astype(int)@(1<<np.arange(11,-1,-1))
    a=(C[ix(v.reshape(-1,12)),0].reshape(-1,5)>0).any(axis=1)
    b=C[ix(z),0]>0
    base=(p==y);w0=.5/np.bincount(y.astype(int))[y.astype(int)]
    y1=y[J];w=.5/np.bincount(y1.astype(int))[y1.astype(int)]
    bg=float(w0[base].sum());bl=float(w[base[J]].sum())
    err=~base[J];Z=(I.astype('datetime64[s]').astype('datetime64[M]').astype(int)*24+(I//3600)%24)*2+p[J]
    groups=[np.flatnonzero(Z==q) for q in np.unique(Z)]
    rng=np.random.default_rng(20261214)
    out={'n':len(J),'global_cut':bg,'local_cut':bl,'shared':int((a&b).sum())}
    for k,m in [('m1',a),('m5',b),('union',a|b)]:
        grp=[(w[idx]*err[idx],int(m[idx].sum())) for idx in groups if m[idx].any()]
        control=[sum(rng.choice(v,s,replace=False).sum() for v,s in grp) for _ in range(256)]
        out[k]=dict(n=int(m.sum()),repairable=int((m&err).sum()),local_oracle=bl+float(w[m&err].sum()),
                    global_oracle=bg+float(w0[J[m&err]].sum()),
                    controls=np.quantile(control,[.025,.5,.975]).tolist())
    return out
if __name__=='__main__':print(json.dumps(run(*map(Path,sys.argv[1:])),indent=2))
