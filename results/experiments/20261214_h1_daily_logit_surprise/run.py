import sys,json,hashlib
from pathlib import Path
from datetime import datetime,timezone
import numpy as np
B=lambda y:int(datetime(y,1,1,tzinfo=timezone.utc).timestamp())
def load(ref,sha,key):
    assert hashlib.sha256(Path(ref).read_bytes()).hexdigest()==sha
    with np.load(ref,allow_pickle=False) as g:
        t,y,prior,p=(g[z] for z in ("t","y","prior",key))
    assert np.all(np.diff(t)>0) and t[-1]<B(2022)
    return t,y.astype(bool),prior,p
def feat(query,t,signal):
    time=t-86400+3600
    idx=np.searchsorted(time,query,side="right")-1
    j=np.maximum(idx,0);prev=np.maximum(idx-1,0)
    ok=(idx>=1)&(time[j]-time[prev]==86400)&(query-time[j]<86400)
    assert np.all(query[ok]>=time[j[ok]])
    x=signal[j].copy();z=signal[prev].copy();x[~ok]=0;z[~ok]=0
    return x,z,ok
def main(ref,daily):
    t,y,prior,p=load(ref,"ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546","cut")
    tt,_,dp,d=load(daily,"2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383","additive")
    assert (tt%86400==0).all() and (t%3600==0).all()
    signal=d-dp;orig=t-3600
    x,z,ok=feat(orig,tt,signal);base=p>prior
    for i in (121,10000,len(t)//2,len(t)-3,len(t)-1):
        alt=signal.copy();alt[tt-86400+3600>orig[i]]*=-1
        Y,Z,U=feat(orig,tt,alt)
        assert np.array_equal(Y[:i+1],x[:i+1]) and np.array_equal(Z[:i+1],z[:i+1]) and np.array_equal(U[:i+1],ok[:i+1])
    edition=tt-86400+3600
    gap=np.r_[False,np.diff(edition)==86400]
    u0=np.r_[0,np.diff(signal)]
    elig=gap&(edition<=orig[t<B(2021)][-1])
    lim=float(np.median(np.abs(u0[elig&(u0!=0)])))
    def wrap(sig):
        j,k,kk=feat(orig,tt,np.where(gap,np.r_[0,np.diff(sig)],0))
        return np.where(np.abs(j)>=lim,np.sign(j),0),np.sign(j),np.where(np.abs(k)>=lim,np.sign(k),0)
    surprise,raw,delayed=wrap(signal)
    for i in (121,10000,len(t)//2,len(t)-3,len(t)-1):
        alt=signal.copy();alt[edition>orig[i]]*=-1
        for a,b in zip(wrap(alt),(surprise,raw,delayed)):
            assert np.array_equal(a[:i+1],b[:i+1])
    gate=surprise!=0
    M=t>=B(2021);A=~M
    def score(y,q):return (q[y].mean()+(~q[~y]).mean())/2
    ym=y[M];bm=base[M];n=len(ym);assert n==8760
    rng=np.random.default_rng(911);b=24
    i=(rng.integers(0,n,size=(1000,(n+b-1)//b,1))+np.arange(b)).reshape(1000,-1)[:,:n]%n
    w=ym[i];w0=np.sum(~w,axis=1);w1=np.sum(w,axis=1)
    assert (w0>0).all() and (w1>0).all()
    out=dict(n=n,train_n=int(A.sum()),eligible_train=int(ok[A].sum()),eligible_monitor=int(ok[M].sum()),gate_monitor=int(gate[M].sum()),threshold=lim,unique_train_editions=int(elig.sum()),baseline=score(ym,bm),arms={})
    for name,e in (("surprise",surprise),("raw_change",raw),("level",np.sign(x)),("lagged_surprise",delayed)):
        nz=e[A][e[A]!=0];anchor=int(nz[0]) if len(nz) else 1
        coeff=min([0,-.01,.01,-.02,.02],key=lambda a:(-score(y[A],(p+a*e>prior)[A]),abs(a),a*anchor))
        q=(p+coeff*e>prior)[M]
        delta=q[i].astype(int)-bm[i].astype(int)
        dd=.5*((delta*w).sum(axis=1)/w1-(delta*~w).sum(axis=1)/w0)
        out["arms"][name]=dict(coeff=coeff,accuracy=score(ym,q),signal_nonzero=int(np.count_nonzero(e[M])),repairs=int(((q==ym)&(bm!=ym)).sum()),new_errors=int(((q!=ym)&(bm==ym)).sum()),interval=[float(z) for z in np.quantile(dd,[.05,.95])])
    print(json.dumps(out,indent=2))
if __name__=="__main__":main(*sys.argv[1:])
