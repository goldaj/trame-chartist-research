import json
from collections import Counter,defaultdict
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
def edges(x):return Counter(zip(x[:-1],x[1:]))
from math import factorial,prod
def det(A):
    A=[list(map(int,r)) for r in A]
    n=len(A);prev=sgn=1
    if n==0:return 1
    for k in range(n-1):
        if not A[k][k]:
            idx=next((i for i in range(k+1,n) if A[i][k]),None)
            if idx is None:return 0
            A[k],A[idx]=A[idx],A[k];sgn=-sgn
        pivot=A[k][k]
        for i in range(k+1,n):
            for j in range(k+1,n):
                num=A[i][j]*pivot-A[i][k]*A[k][j]
                v,rem=divmod(num,prev);assert rem==0
                A[i][j]=v
            A[i][k]=0
        prev=pivot
    return sgn*A[-1][-1]
import random
def count(g,start,end):
    keys=[(a,b) for (a,b),m in g.items() if m]
    if not keys:return int(start==end)
    v={j for a,b in keys for j in (a,b)}
    if start not in v or end not in v:return 0
    d=Counter()
    for (a,b) in keys:d[a]+=g[a,b]
    z=sorted(v-{end})
    if any(d[a]==0 for a in z):return 0
    mat=[[d[a]-g[a,a] if i==j else -g[a,c] for j,c in enumerate(z)] for i,a in enumerate(z)]
    N=det(mat)*prod(factorial(d[a]-1+(a==end)) for a in v)
    D=prod(factorial(g[k]) for k in keys)
    x,r=divmod(N,D);assert x>=0 and r==0
    return x
def euler(x,rng=None,j=None):
    g=edges(x);v=sorted(set(x));a,e=x[0],x[-1];out=[a];c=count(g,a,e)
    if j is None:j=rng.randrange(c)
    for _ in range(len(x)-1):
        pool=[]
        for b in v:
            if g[a,b]:
                g[a,b]-=1;w=count(g,b,e);g[a,b]+=1
                pool.append((b,w))
        assert sum(w for _,w in pool)==c
        for b,w in pool:
            if j<w:break
            j-=w
        assert j<w
        g[a,b]-=1;c=w;a=b;out.append(b)
    assert j==0 and a==e and not any(g.values()) and edges(out)==edges(x) and Counter(out)==Counter(x)
    return out
def encode_rows(w):
    rng=random.Random(20261213)
    U=np.array([euler(x,rng) for x in w])
    return [np.array([parser(x)[0] for x in w]),
            np.array([parser(x)[0] for x in U])],U
def fixture():
    x=[0,1,0,2,1,0];v=[0,1,2,1,0,0]
    assert sorted(x)==sorted(v) and x[0]==v[0] and x[-1]==v[-1]
    assert not np.array_equal(parser(x)[0],parser(v)[0])
    seen={}; collision=False
    for z in product(range(3),repeat=7):
        a,b=parser(z); key=z[0],z[-1],tuple(sorted(edges(z).items()))
        if key in seen and not np.array_equal(a,seen[key]):collision=True;break
        seen[key]=a
    assert collision
    for j in range(1,len(x)+1):
        a,b=parser(x[:j]); assert b==[v for v in parser(x)[1] if v[0]<j]
def main():
    fixture()
    C=defaultdict(list)
    for z in product(range(3),repeat=8):C[z[0],z[-1],tuple(sorted(edges(z).items()))].append(z)
    for v in C.values():
        assert [tuple(euler(v[0],j=k)) for k in range(len(v))]==v
    end,a=read("H1",Path("input"),H)
    k=np.searchsorted(end,END);end,a=end[:k],a[:k]
    pin=sha256(end.astype("<i8").tobytes()+a.astype("<f8").tobytes()).hexdigest()
    assert pin=="bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3"
    t,p=daily(end-H,a[:,3]);tv,v=daily(end-H,a[:,4]);np.testing.assert_array_equal(t,tv)
    i=cohort(t);target=t[i+1];y=p[i+1,-1]>p[i,-1]
    assert target.max()<END
    plain=encode(t,p,i,v)["additive"]
    w=np.rint(np.log(p[i]/p[i,:1])/.0025).astype("i8")
    AA,U=encode_rows(w)
    w2=w[:113].copy();w2[-3:]+=np.arange(24)**2
    BB,U2=encode_rows(w2)
    np.testing.assert_array_equal(U[:110],U2[:110])
    for A,B in zip(AA,BB):np.testing.assert_array_equal(A[:110],B[:110])
    assert np.any(AA[0]!=AA[1])
    ix=[]; P=[[],[],[]]; prior=[]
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
    diff=[ba(i,hits[1])-ba(i,hits[2]) for i in draws]
    assert abs(R[1]["ba"]-.5230749551389035)<1e-12
    print(json.dumps(dict(n=len(y),results=R,words_altered=int(np.any(w[ix]!=U[ix],axis=1).sum()),direct_ci=np.quantile(diff,[.025,.975]).tolist(),order_distinct=int(np.any(AA[0][ix]!=AA[1][ix],axis=1).sum()),closed=int(np.sum(AA[0][ix,0]>0)))))
if __name__=="__main__":main()
