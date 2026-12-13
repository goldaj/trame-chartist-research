import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.s3r_d1.compass_d1 import daily,cohort,DAY,END
from research.s3r_d1.twin import encode
from research.s3r_exotic.orbit import ridge
from research.token_grammar.wickchoir import read
H=3600
def encode_word(x):
    q=x[:,-1];eq=x==q[:,None]
    return np.c_[np.mean(x>0,axis=1),np.mean(x<0,axis=1),q,
                 np.mean(np.diff(x,axis=1)!=0,axis=1),np.cumprod(eq[:,::-1],axis=1).sum(axis=1)/23,
                 (x[:,-11:].mean(axis=1)-x[:,:11].mean(axis=1))/2,np.argmax(eq,axis=1)/22]
def encode_rows(w):
    U=np.c_[w[:,0],np.roll(w[:,1:-1],7,axis=1),w[:,-1]]
    assert np.array_equal(np.sort(U,axis=1),np.sort(w,axis=1)) and np.array_equal(U[:,[0,-1]],w[:,[0,-1]])
    A,B=encode_word(w),encode_word(U)
    np.testing.assert_array_equal(A[:,:3],B[:,:3])
    return [A,B,A[:,:3]]
def fixture():
    x=np.array([[-1]*8+[0]*7+[1]*8,[-1]+[1]*7+[-1]*7+[0]*7+[1]])
    a=encode_word(x)
    assert np.array_equal(a[0,:3],a[1,:3]) and a[0,4]>a[1,4]
    assert np.allclose(encode_word(np.zeros((1,23)))[0],[0,0,0,0,1,0,0])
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
    w=np.sign(p[i,-1,None]-p[i,:-1]).astype('i8')
    AA=encode_rows(w)
    w2=w[:113].copy();w2[-3:]*=-1
    for A,B in zip(AA,encode_rows(w2)):np.testing.assert_array_equal(A[:110],B[:110])
    assert np.any(AA[0]!=AA[1])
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
    ci=[np.quantile([ba(i,hits[1])-ba(i,hits[k]) for i in draws],[.025,.975]).tolist() for k in (2,3)]
    print(json.dumps(dict(n=len(y),results=R,order_distinct=int(np.any(AA[0][ix]!=AA[1][ix],axis=1).sum()),uniform=int(np.sum(np.all(w[ix]==w[ix,-1,None],axis=1))),direct_ci=ci)))
if __name__=="__main__":main()
