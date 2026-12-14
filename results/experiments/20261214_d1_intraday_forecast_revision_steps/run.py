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
def feat(orig,t,signal):
    time=t-3600
    q=orig[:,None]-np.arange(48,0,-1)*3600
    j=np.searchsorted(time,q);k=np.minimum(j,len(time)-1)
    ok=np.all(time[k]==q,axis=1)
    def step(r):return np.sign(np.sign(np.diff(r,axis=1)).sum(axis=1))
    u=signal[k[:,24:]];v=signal[k[:,:24]]
    x=step(u);z=step(v)
    e=np.sign(u[:,-1]-u[:,0]);m=np.sign(u.mean(axis=1))
    assert step(np.array([[0,1,2,-1,0],[0,2,1,-1,0]])).tolist()==[1,0]
    e[~ok]=0;m[~ok]=0
    x[~ok]=0;z[~ok]=0
    return x,z,e,m,ok
def main(ref,hour):
    t,y,prior,p=load(ref,"2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383","additive")
    tt,_,dp,d=load(hour,"ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546","cut")
    assert (t%86400==0).all() and (tt%3600==0).all()
    signal=d-dp;orig=t-86400
    x,z,e,m,ok=feat(orig,tt,signal);base=p>prior
    for i in (121,400,len(t)//2,len(t)-3,len(t)-1):
        alt=signal.copy();alt[tt-3600>orig[i]-3600]*=-1
        Y,Z,E,D,U=feat(orig,tt,alt)
        assert np.array_equal(e[:i+1],E[:i+1]) and np.array_equal(m[:i+1],D[:i+1])
        assert np.array_equal(Y[:i+1],x[:i+1]) and np.array_equal(Z[:i+1],z[:i+1]) and np.array_equal(U[:i+1],ok[:i+1])
    s=2*base.astype(int)-1;gate=x*s<0
    M=t>=B(2021);A=~M
    def score(y,q):return (q[y].mean()+(~q[~y]).mean())/2
    ym=y[M];bm=base[M];n=len(ym);assert n==365
    rng=np.random.default_rng(911);b=7
    i=(rng.integers(0,n,size=(1000,(n+b-1)//b,1))+np.arange(b)).reshape(1000,-1)[:,:n]%n
    w=ym[i];w0=np.sum(~w,axis=1);w1=np.sum(w,axis=1)
    assert (w0>0).all() and (w1>0).all()
    out=dict(n=n,train_n=int(A.sum()),eligible_train=int(ok[A].sum()),eligible_monitor=int(ok[M].sum()),gate_monitor=int(gate[M].sum()),baseline=score(ym,bm),arms={})
    for name,e in (("steps",x),("endpoints",e),("bag_level",m),("lagged_steps",z)):
        nz=e[A][e[A]!=0];anchor=int(nz[0]) if len(nz) else 1
        coeff=min([0,-.01,.01,-.02,.02],key=lambda a:(-score(y[A],(p+a*e>prior)[A]),abs(a),a*anchor))
        q=(p+coeff*e>prior)[M]
        delta=q[i].astype(int)-bm[i].astype(int)
        dd=.5*((delta*w).sum(axis=1)/w1-(delta*~w).sum(axis=1)/w0)
        out["arms"][name]=dict(coeff=coeff,accuracy=score(ym,q),signal_nonzero=int(np.count_nonzero(e[M])),repairs=int(((q==ym)&(bm!=ym)).sum()),new_errors=int(((q!=ym)&(bm==ym)).sum()),interval=[float(z) for z in np.quantile(dd,[.05,.95])])
    print(json.dumps(out,indent=2))
if __name__=="__main__":main(*sys.argv[1:])
