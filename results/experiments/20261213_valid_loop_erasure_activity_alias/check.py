import json
from itertools import product
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.s3r_d1.compass_d1 import daily,cohort,DAY,END
from research.s3r_d1.twin import encode
from research.s3r_exotic.orbit import ridge
from research.token_grammar.wickchoir import read
H=3600
def parser(row):
    pos={}; stack=[]; journal=[]
    for j,k in enumerate(row):
        if stack and k==stack[-1]:continue
        if k not in pos:
            pos[k]=len(stack);stack.append(k)
        else:
            d=pos[k]+1; removed=stack[d:]
            journal.append((j,len(removed),sum(a-k for a in removed)))
            for x in removed:del pos[x]
            del stack[d:]
    return np.array([len(journal)/23,sum(v[1] for v in journal)/23,len(stack)/24,np.tanh(sum(v[2] for v in journal)/100)]),journal
def encode_rows(w):
    return [np.array([parser(x)[0] for x in w]),
            np.array([parser(np.r_[x[:1],x[-2:0:-1],x[-1:]])[0] for x in w])]
def fixture():
    x=[0,1,0,2,1,0];v=[0,1,2,1,0,0]
    assert sorted(x)==sorted(v) and x[0]==v[0] and x[-1]==v[-1]
    assert not np.array_equal(parser(x)[0],parser(v)[0])
    for j in range(1,len(x)+1):
        a,b=parser(x[:j]); assert b==[v for v in parser(x)[1] if v[0]<j]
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
    w=np.rint(np.log(p[i]/p[i,:1])/.0025).astype("i8")
    AA=encode_rows(w)
    w2=w[:113].copy();w2[-3:]+=np.arange(24)**2
    for A,B in zip(AA,encode_rows(w2)):np.testing.assert_array_equal(A[:110],B[:110])
    assert np.any(AA[0]!=AA[1])
    def true_count(w):return int(np.count_nonzero(np.diff(w)))
    def from_stats(x):return int(round(23*x[0]+23*x[1]+24*x[2]-1))
    pairs=0
    for z in product(range(3),repeat=8):
        for j in range(1,9):
            assert from_stats(parser(z[:j])[0])==true_count(z[:j])
            pairs+=1
    C=np.count_nonzero(np.diff(w,axis=1),axis=1)
    assert np.array_equal(C,np.array([from_stats(x) for x in AA[0]]))
    assert np.allclose(AA[1]@np.array([23,23,24,0])-1,
          np.count_nonzero(np.diff(np.c_[w[:,0],w[:,-2:0:-1],w[:,-1]],axis=1),axis=1))
    Cv=np.array([from_stats(a) for a in AA[1]])
    raw=C[:,None]/23
    AA=AA+[raw,np.c_[raw,AA[0][:,[0,1,3]]]]
    ix=[]; P=[[] for _ in range(5)]; prior=[]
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
    assert abs(R[1]['ba']-.5230749551389035)<1e-12 and abs(R[2]['ba']-.5181646712981902)<1e-12
    print(json.dumps(dict(prefixes=pairs,changed_activity=int(np.sum(C[ix]!=Cv[ix])),n=len(y),results=R,order_distinct=int(np.any(AA[0][ix]!=AA[1][ix],axis=1).sum()),closed=int(np.sum(AA[0][ix,0]>0)))))
if __name__=="__main__":main()
