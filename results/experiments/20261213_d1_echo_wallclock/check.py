import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.s3r_d1.compass_d1 import daily,cohort,DAY,END
from research.s3r_d1.twin import encode
from research.s3r_exotic.orbit import ridge
from research.token_grammar.wickchoir import read
H=3600
def profile(p):
    z=np.diff(np.log(np.c_[np.r_[p[0,0],p[:-1,-1]],p]),axis=1)
    r=np.sign(np.sum(z,axis=1))
    w=z-z.mean(axis=1,keepdims=True)
    s=np.linalg.norm(w,axis=1,keepdims=True)
    return np.divide(w,s,out=np.zeros_like(w),where=s>1e-14),r
def tokens(p,i):
    a,d=profile(p)
    k=i[:,None]-np.array([1,2,7])
    T=a[k]
    R=np.roll(T,6,axis=-1)
    np.testing.assert_array_equal(np.sort(R,axis=-1),np.sort(T,axis=-1))
    def form(b,c):
        f=np.sum(b[:,None,:]*c,axis=-1)
        return np.c_[f,f*d[k]]
    return [form(a[i],T),form(a[i],R),form(np.sort(a[i],axis=-1),np.sort(T,axis=-1))]
def fixture():
    w=np.zeros(24);w[2]=.04
    y=w-w.mean()
    assert y@y>y@np.roll(y,6)
    p=np.exp(np.cumsum(np.tile(w,9))).reshape(9,24)
    A=tokens(p,np.array([8]))
    assert A[0][0,0]>.9999 and A[1][0,0]<.1
    assert np.all(profile(np.ones((9,24)))[0]==0)
def main():
    fixture()
    end,a=read("H1",Path("input"),H)
    k=np.searchsorted(end,END);end,a=end[:k],a[:k]
    pin=sha256(end.astype("<i8").tobytes()+a.astype("<f8").tobytes()).hexdigest()
    assert pin=="bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3"
    t,p=daily(end-H,a[:,3]);tv,v=daily(end-H,a[:,4]);np.testing.assert_array_equal(t,tv)
    i=cohort(t);target=t[i+1];y=p[i+1,-1]>p[i,-1]
    assert target.max()<END
    plain=encode(t,p,i,v)["additive"]
    assert np.all(t[i]-t[i-8]==8*DAY)
    AA=tokens(p,i)
    stop=i[400]+1
    for A,B in zip(AA,tokens(p[:stop],i[:401])):np.testing.assert_array_equal(A[:401],B)
    ix=[]; P=[[],[],[],[]]; prior=[]
    for yr in range(2017,2022):
        s=int(np.datetime64(str(yr),"s").astype(int));e=int(np.datetime64(str(yr+1),"s").astype(int))
        tr=target<s-20*DAY;te=(target>=s)&(target<e)
        b=ridge(plain[tr],plain[te],y[tr]);p0=ridge(plain[tr],plain[tr],y[tr]);res=y[tr]-p0
        ix.extend(np.flatnonzero(te));prior.extend([y[tr].mean()]*te.sum());P[0].extend(b)
        for A,arr in zip(AA,P[1:]):
            cp=A[tr].mean(axis=0);sd=np.maximum(A[tr].std(axis=0),.01)
            X=(A[tr]-cp)/sd
            beta=np.linalg.solve(X.T@X/len(X)+.1*np.eye(X.shape[1]),X.T@res/len(X))
            d=np.clip((A[te]-cp)/sd@beta,-.05,.05)
            arr.extend(np.clip(b+d,0,1))
    f=Path("daily39/private_predictions.npz")
    assert sha256(f.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
    with np.load(f,allow_pickle=False) as g:
        for name,val in [("t",target[ix]),("y",y[ix]),("prior",prior)]:np.testing.assert_array_equal(g[name],val)
        np.testing.assert_allclose(g["additive"],P[0],rtol=0,atol=1e-12)
        np.testing.assert_array_equal(g["additive"]>g["prior"],np.asarray(P[0])>prior)
    t,y=target[ix],y[ix];prior=np.array(prior);P=np.array(P);hits=(P>prior)==y
    assert len(y)==1826
    rng=np.random.default_rng(20261213)
    Y=t.astype("datetime64[s]").astype("datetime64[Y]")
    M=t.astype("datetime64[s]").astype("datetime64[M]")
    blocks=[[np.flatnonzero(M==m) for m in np.unique(M[Y==j])] for j in np.unique(Y)]
    def ba(i,u):return float((np.mean(u[i][y[i]])+np.mean(u[i][~y[i]]))/2)
    draws=[np.concatenate([v[k] for v in blocks for k in rng.integers(len(v),size=len(v))]) for _ in range(1000)]
    R=[]
    for j,hit in enumerate(hits):
        boot=[ba(i,hit)-ba(i,hits[0]) for i in draws]
        R.append(dict(ba=ba(np.arange(len(y)),hit),brier=float(np.mean((P[j]-y)**2)),
                 repairs=int(sum(hit&~hits[0])),harms=int(sum(~hit&hits[0])),ci=np.quantile(boot,[.025,.975]).tolist()))
    print(json.dumps(dict(n=len(y),results=R,direct_ci=np.quantile([ba(i,hits[1])-ba(i,hits[2]) for i in draws],[.025,.975]).tolist(),median=np.median(AA[0][ix,:3],axis=0).tolist())))
if __name__=="__main__":main()
