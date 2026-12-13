from pathlib import Path
from hashlib import sha256
import json
import numpy as np
from research.s3r_d1.compass_d1 import daily,cohort,DAY,END
from research.s3r_d1.twin import encode
from research.s3r_exotic.orbit import ridge
from research.token_grammar.wickchoir import read
H=3600
SEM="bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3"
REF="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"

def word(path,anchors):
    r=(path[:23,None]>anchors[None,:]).sum(1)
    z=np.diff(r)
    v=z[z!=0]
    return v+3-(v>0)

def vectors(v):
    m=len(v);n=np.bincount(v,minlength=6).astype(float)
    obs=np.bincount(v[:-1]*6+v[1:],minlength=36).astype(float)
    expected=(np.outer(n,n)-np.diag(n))/m if m>=2 else np.zeros((6,6))
    assert np.isclose(obs.sum(),expected.sum())
    return n/22,obs/21,expected.flatten()/21

def extract(p,g):
    a=[];b=[];c=[];m=[]
    for j in g:
        w=word(p[j],p[j-1:j-4:-1,-1]);m.append(len(w))
        f,h,e=vectors(w);a.append(f);b.append(h);c.append(e)
    return np.array(a),np.array(b),np.array(c),np.array(m)

def ba(y,hit,idx):
    q=y[idx]; h=hit[idx]
    return float((np.mean(h[q])+np.mean(h[~q]))/2)

def rescale(a,b,y):
    norm=np.maximum(.01,a.std(0));avg=a.mean(0)
    X=np.c_[np.ones(len(a)),(a-avg)/norm]
    Z=np.c_[np.ones(len(b)),(b-avg)/norm]
    w=np.linalg.solve(X.T@X/len(y)+np.diag([0]+[.1]*a.shape[1]),X.T@y/len(y))
    return np.clip(Z@w,0,1)

def main():
    a,b,c=vectors(np.array([2,4,0]));j,k,l=vectors(np.array([0,4,2]))
    np.testing.assert_array_equal(a,j);np.testing.assert_array_equal(c,l);assert not np.array_equal(b,k)
    end,raw=read("H1",Path("input"),H);k=np.searchsorted(end,END)
    end,raw=end[:k],raw[:k]
    assert sha256(end.astype("<i8").tobytes()+raw.astype("<f8").tobytes()).hexdigest()==SEM
    t,p=daily(end-H,raw[:,3]);q,v=daily(end-H,raw[:,4]);np.testing.assert_array_equal(t,q)
    g=cohort(t);target=t[g+1];y=p[g+1,-1]>p[g,-1]
    F=encode(t,p,g,v)["additive"];assert F.shape[1]==14
    N,O,E,m=extract(p,g)
    perturb=p.copy();perturb[g[0],-1]*=10
    for A,B in zip(extract(p,g[:1]),extract(perturb,g[:1])):np.testing.assert_array_equal(A,B)
    A=[F,np.c_[F,N],np.c_[F,N,O],np.c_[F,N,E],N,np.c_[N,O],np.c_[N,E]]
    own=A[-3:]
    ref=Path("daily39/private_predictions.npz");assert sha256(ref.read_bytes()).hexdigest()==REF
    C=np.load(ref);P=[];Y=[];T=[];R=[];M=[];fold={}
    for yr in range(2017,2022):
        s=int(np.datetime64(str(yr),"s").astype(int));e=int(np.datetime64(str(yr+1),"s").astype(int))
        tr=target<s-20*DAY;te=(target>=s)&(target<e)
        prior=y[tr].mean();q=np.array([ridge(v[tr],v[te],y[tr]) for v in A]+[rescale(v[tr],v[te],y[tr]) for v in own]).T
        P.extend(q);Y.extend(y[te]);T.extend(target[te]);R.extend([prior]*int(te.sum()));M.extend(m[te])
        h=(q>prior)==y[te,None];fold[yr]=[ba(y[te],i,np.arange(len(h))) for i in h.T]
    P,Y,T,R,M=map(np.asarray,(P,Y,T,R,M))
    for k,W in [("t",T),("y",Y),("prior",R)]:np.testing.assert_array_equal(C[k],W)
    np.testing.assert_allclose(C["additive"],P[:,0],rtol=0,atol=1e-12)
    hit=(P>R[:,None])==Y[:,None];idx=np.arange(len(Y))
    mo=T.astype("datetime64[s]").astype("datetime64[M]");groups=[np.flatnonzero(mo==j) for j in np.unique(mo)]
    rng=np.random.default_rng(20261213)
    draws=[np.concatenate([groups[x] for x in rng.integers(len(groups),size=len(groups))]) for _ in range(1000)]
    metrics=[]
    for i,W in enumerate(hit.T):
        ci=np.quantile([ba(Y,W,d)-ba(Y,hit[:,0],d) for d in draws],[.025,.975])
        metrics.append(dict(ba=ba(Y,W,idx),brier=float(np.mean((P[:,i]-Y)**2)),
                  ci=ci.tolist(),repairs=int((W&~hit[:,0]).sum()),harms=int((~W&hit[:,0]).sum())))
    order=[]
    for i,j in [(2,3),(5,6),(8,9)]:
        ci=np.quantile([ba(Y,hit[:,i],d)-ba(Y,hit[:,j],d) for d in draws],[.025,.975])
        oracle=ba(Y,hit[:,i]|hit[:,j]|hit[:,0],idx)
        order.append(dict(ordered=i,permuted=j,ci=ci.tolist(),oracle=oracle,
            decisions_different=int((hit[:,i]!=hit[:,j]).sum())))
    weight=np.where(Y,.5/Y.sum(),.5/(~Y).sum())
    base=P[:,0]>R;win=hit[:,0]
    groups=[np.flatnonzero((mo==m)&(base==b)) for m in np.unique(mo) for b in (False,True) if np.any((mo==m)&(base==b))]
    assert sum(map(len,groups))==1826
    rng=np.random.default_rng(20261213)
    res={}
    for i,j in [(5,6),(8,9)]:
        flags=np.c_[hit[:,i]!=win,hit[:,j]!=win]
        e=(~win)*weight
        b=float(np.sum(win*weight))
        u=flags.any(1)
        real=float(b+e[u].sum())
        exact=float(b+sum(e[g].sum()*u[g].mean() for g in groups))
        vec=np.full(1000,b)
        for g in groups:
            mp=[]
            for shift in range(len(g)):
                F=np.roll(flags[g],shift,axis=0)
                assert np.array_equal(F.sum(0),flags[g].sum(0)) and (F[:,0]&F[:,1]).sum()==(flags[g,0]&flags[g,1]).sum()
                mp.append(float(e[g][F.any(1)].sum()))
            vec+=np.asarray(mp)[rng.integers(len(g),size=len(vec))]
        res[str(i)]=dict(real=real,exact_expected=exact,quantiles=np.quantile(vec,[.025,.5,.975]).tolist(),
              exceed_or_equal=int((vec>=real-1e-14).sum()),switch_union=int(u.sum()),
              observable_intersection=int((flags[:,0]&flags[:,1]).sum()))
    print(json.dumps(dict(n=len(Y),strata=len(groups),source_sha=SEM,twin_sha=REF,results=res)))
if __name__=="__main__":main()
