import sys,json,hashlib
from pathlib import Path
import numpy as np
def route(t,issue,z,delay):
    j=0;run=0;state=np.zeros(len(t),bool);size=np.zeros(len(t),int)
    for k,q in enumerate(issue):
        while j<len(t) and t[j]+delay<q:
            assert j<k
            r=z[j]
            if r<0:run=0
            elif r>0:run=min(2,run+1)
            j+=1
        state[k]=run==2;size[k]=j
    return state,size
def main(ref):
    assert hashlib.sha256(Path(ref).read_bytes()).hexdigest()=="bbb299ebc39cacce3359aa41cb0adf5c3d8cc7d4ec6923ca8c3b6282810e324f"
    with np.load(ref,allow_pickle=False) as g:
        t,y,prior,p,v=(g[k] for k in ("t","y","prior","base","wick_short"))
    assert len(t)==1826 and t[0]==1483228800 and t[-1]<1640995200 and np.all(np.diff(t)==86400)
    b=p>prior;a=v>prior
    assert (((a==y)&(b!=y)).sum(),((a!=y)&(b==y)).sum())==(89,66)
    z=(a==y).astype(int)-(b==y).astype(int)
    issue=t-86400
    def score(y,q):return (q[y].mean()+(~q[~y]).mean())/2
    n=len(y)
    rng=np.random.default_rng(911);bsize=7
    ix=(rng.integers(0,n,size=(1000,(n+bsize-1)//bsize,1))+np.arange(bsize)).reshape(1000,-1)[:,:n]%n
    w=y[ix];w0=np.sum(~w,axis=1);w1=np.sum(w,axis=1)
    out=dict(n=n,baseline=score(y,b),arms={})
    for name,d in (("fast",0),("slower",7*86400),("always",None)):
        if d is None: m=np.ones(n,dtype=bool)
        else:
            m,past=route(t,issue,z,d)
            for k in (0,600,1000,n-1):
                alt=z.copy();alt[past[k]:]*=-1
                mm,pp=route(t[:k+1],issue[:k+1],alt,d)
                assert np.array_equal(mm,m[:k+1]) and np.array_equal(pp,past[:k+1])
        q=np.where(m,a,b)
        delta=q[ix].astype(int)-b[ix].astype(int)
        dd=.5*((delta*w).sum(axis=1)/w1-(delta*~w).sum(axis=1)/w0)
        out["arms"][name]=dict(score=score(y,q),candidate_choice=int(m.sum()),repairs=int(((q==y)&(b!=y)).sum()),new_errors=int(((q!=y)&(b==y)).sum()),CI=np.quantile(dd,[.05,.95]).tolist())
    print(json.dumps(out,indent=2))
if __name__=="__main__":main(*sys.argv[1:])
