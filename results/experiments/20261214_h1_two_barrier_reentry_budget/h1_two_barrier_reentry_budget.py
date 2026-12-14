from valid_two_barrier_reentry_market import load,emit
from pathlib import Path
from hashlib import sha256
from collections import defaultdict
import datetime as dt,numpy as np,sys,json
def run(p,pred):
    t,P=load(p,2021)
    assert sha256(pred.read_bytes()).hexdigest()=="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
    with np.load(pred,allow_pickle=False) as g:
        z=g['t'];assert (z%3600==0).all() and z.max()<1640995200 and np.all(np.diff(z)>0)
        G=np.searchsorted(z,(t+2)*3600);ix=np.minimum(G,len(z)-1)
        keep=(G<len(z))&(z[ix]==(t+2)*3600)
        y=g['y'][ix[keep]].astype(bool);cut=g['cut'][ix[keep]]>g['prior'][ix[keep]]
    mon=np.array([dt.datetime.fromtimestamp(int((j+1)*3600),tz=dt.timezone.utc).month for j in t[keep]])
    err=cut!=y;n1=y.sum();n0=(~y).sum();w=np.where(y,.5/n1,.5/n0)
    base=float(w[~err].sum());R=np.random.default_rng(20261214)
    out=dict(n=len(y),n_classes=[int(n0),int(n1)],cut=base,threshold={})
    for b in (10,25):
        A,a=emit(P[keep],b,1);B,z=emit(P[keep],b,5);M=a>0;Q=z>0;V=np.abs(A)>=2
        assert np.all(~Q|M) and np.all(~M|V)
        def s(u):
            return dict(n=int(u.sum()),errors=[int((u&err&~y).sum()),int((u&err&y).sum())],oracle=float(base+w[u&err].sum()))
        pbo=[]
        for i in range(50):
            g=np.zeros(len(y),bool)
            for m in set(mon):
                u=np.flatnonzero(V&(mon==m));n=int((M&(mon==m)).sum())
                g[R.choice(u,n,replace=False)]=True
            assert g.sum()==M.sum()
            pbo.append(float(base+w[g&err].sum()))
        out['threshold'][str(b)]=dict(m1=s(M),m5=s(Q),m1_exclusive=s(M&~Q),both_barriers=s(V),placebo_percentiles=np.percentile(pbo,[2.5,50,97.5]).tolist())
    return out
if __name__=='__main__':print(json.dumps(run(*map(Path,sys.argv[1:])),indent=2))
