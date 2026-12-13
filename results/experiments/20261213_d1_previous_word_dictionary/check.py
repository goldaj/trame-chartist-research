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
def vocab(w,k):
    return {tuple(w[j:j+n]) for n in range(1,k+1) for j in range(len(w)-n+1)}
def parse(w,D,k):
    out=[];n=0;z=0
    while n<len(w):
        j=next((j for j in range(min(k,len(w)-n),0,-1) if tuple(w[n:n+j]) in D),0)
        z+=not j
        j=max(1,j);out.append(tuple(w[n:n+j]));n+=j
    assert tuple(g for t in out for g in t)==tuple(w)
    polarity=[t[0] for t in out if len(t)>=2]
    return len(out)/len(w),max(map(len,out))/6,z/len(w),sum(polarity)/len(polarity) if polarity else 0
def encode_rows(w,i):
    rng=random.Random(20261213)
    U=np.array([euler(x,rng) for x in w])
    A=[];B=[];C=[]
    for j in i:
        cur,prev,alt=w[j],w[j-1],U[j-1]
        assert vocab(prev,2)==vocab(alt,2)
        A.append(parse(cur,vocab(prev,6),6));B.append(parse(cur,vocab(alt,6),6));C.append(parse(cur,vocab(prev,2),2))
    return [np.asarray(L) for L in (A,B,C)],U
def fixture():
    x=(-1,0,-1,1,-1); p=(-1,1,-1,0,-1)
    assert edges(x)==edges(p) and vocab(x,2)==vocab(p,2) and vocab(x,3)!=vocab(p,3)
    assert parse(x,vocab(x,6),6)!=parse(x,vocab(p,6),6)
    assert parse([1,1],set(),6)[2]==1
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
    assert np.all(t[i]-t[i-2]==2*DAY)
    w=np.sign(np.diff(np.c_[np.r_[p[0,0],p[:-1,-1]],p],axis=1)).astype("i8")
    AA,U=encode_rows(w,i)
    stop=i[400]+1
    BB,U2=encode_rows(w[:stop],i[:401])
    np.testing.assert_array_equal(U[:stop],U2)
    for A,B in zip(AA,BB):np.testing.assert_array_equal(A[:401],B)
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
    diff=[ba(i,hits[1])-ba(i,hits[2]) for i in draws]
    print(json.dumps(dict(n=len(y),results=R,words_altered=int(np.any(w[i[ix]-1]!=U[i[ix]-1],axis=1).sum()),direct_ci=np.quantile(diff,[.025,.975]).tolist(),order_distinct=int(np.any(AA[0][ix]!=AA[1][ix],axis=1).sum()),mean_token_fractions=[float(A[ix,0].mean()) for A in AA])))
if __name__=="__main__":main()
