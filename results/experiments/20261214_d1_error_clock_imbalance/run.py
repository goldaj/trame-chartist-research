import sys,json,hashlib
from pathlib import Path
from datetime import datetime,timezone
import numpy as np
B=lambda y:int(datetime(y,1,1,tzinfo=timezone.utc).timestamp())
def make(t,e,h,k):
    cut=t-2*h
    ind=np.searchsorted(t,cut)
    raw=ind[:,None]-np.arange(k-1,-1,-1)
    use=(raw>=0).all(axis=1)&(ind<len(t))
    j=raw.clip(0,len(t)-1)
    use &=(t[j]==cut[:,None]-np.arange(k-1,-1,-1)*h).all(axis=1)
    v=e[j];pos=v==1;neg=v==-1
    use &=pos.any(axis=1)&neg.any(axis=1)
    g=np.arange(k)
    maxpos=np.where(pos,g,-1).max(axis=1);maxneg=np.where(neg,g,-1).max(axis=1)
    minpos=np.where(pos,g,k).min(axis=1);minneg=np.where(neg,g,k).min(axis=1)
    cp,cn=pos.sum(axis=1),neg.sum(axis=1)
    signals=np.array([(maxpos-maxneg)/(k-1),(cp-cn)/np.maximum(cp+cn,1),(minneg-minpos)/(k-1)]).T
    signals[~use,:]=0
    return signals,use
def main(ref):
    h=86400;k=48
    assert hashlib.sha256(Path(ref).read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
    with np.load(ref,allow_pickle=False) as g:
        t,y,prior,p=(g[z] for z in ("t","y","prior","additive"))
    assert B(2017)<=t[0] and t[-1]<B(2022) and (np.diff(t)>0).all()
    y=y.astype(bool);base=p>prior
    e=y.astype(int)-base.astype(int)
    F,support=make(t,e,h,k)
    for m in (120,400,len(t)//2,len(t)-2,len(t)-1):
        # Alter unavailable outcomes, including the actual target.
        yp=y.copy();yp[t>t[m]-2*h]=~yp[t>t[m]-2*h]
        G,U=make(t,yp.astype(int)-base.astype(int),h,k)
        assert np.array_equal(F[:m+1],G[:m+1]) and np.array_equal(support[:m+1],U[:m+1])
    M=t>=B(2021);A=~M
    def score(y,q):return (q[y].mean()+(~q[~y]).mean())/2
    rng=np.random.default_rng(911);n=int(M.sum());b=7
    assert n==365 and (t%86400==0).all()
    i=(rng.integers(0,n,size=(1000,(n+b-1)//b,1))+np.arange(b)).reshape(1000,-1)[:,:n]%n
    ym=y[M];bm=base[M];w=ym[i];w0=np.sum(~w,axis=1);w1=np.sum(w,axis=1)
    assert (w0>0).all() and (w1>0).all()
    out=dict(n=n,train_n=int(A.sum()),eligible_monitor=int(support[M].sum()),eligible_train=int(support[A].sum()),baseline=score(ym,bm),arms={})
    for j,key in enumerate(("actual_clock","counts","reflected_clock")):
        x=F[:,j]
        coeff=min([0,-.01,.01,-.02,.02],key=lambda a:(-score(y[A],(p+a*x>prior)[A]),abs(a),a))
        q=(p+coeff*x>prior)[M]
        delta=q[i].astype(int)-bm[i].astype(int)
        dd=.5*((delta*w).sum(axis=1)/w1-(delta*~w).sum(axis=1)/w0)
        out["arms"][key]=dict(coeff=coeff,accuracy=score(ym,q),signal_nonzero=int(np.count_nonzero(x[M])),repairs=int(((q==ym)&(bm!=ym)).sum()),new_errors=int(((q!=ym)&(bm==ym)).sum()),interval=[float(z) for z in np.quantile(dd,[.05,.95])])
    print(json.dumps(out,indent=2))
if __name__=="__main__":main(*sys.argv[1:])
