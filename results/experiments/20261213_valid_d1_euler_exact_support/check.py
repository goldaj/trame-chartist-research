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
def euler(x,rng):
    d=defaultdict(list)
    for u,v in zip(x[:-1],x[1:]):d[u].append(v)
    for v in d.values():rng.shuffle(v)
    out=[];stack=[x[0]]
    while stack:
        u=stack[-1]
        if d[u]:stack.append(d[u].pop())
        else:out.append(stack.pop())
    out=out[::-1]
    assert len(out)==len(x) and out[0]==x[0] and out[-1]==x[-1] and edges(out)==edges(x) and Counter(out)==Counter(x)
    return out
def encode_rows(w):
    rng=np.random.default_rng(20261213)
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
def count(w):
    g=edges(w);v=set(w);end=w[-1]
    d=Counter()
    for (a,b),m in g.items():d[a]+=m
    z=sorted(v-{end})
    mat=[[sum(g[a,b] for b in v if b!=a) if i==j else -g[a,c] for j,c in enumerate(z)] for i,a in enumerate(z)]
    N=det(mat)*prod(factorial(d[a]-1+(a==end)) for a in v)
    D=prod(factorial(m) for m in g.values())
    x,r=divmod(N,D);assert x>=1 and r==0
    return x
def test():
    C=defaultdict(list)
    for x in product(range(3),repeat=8):C[x[0],x[-1],tuple(sorted(edges(x).items()))].append(x)
    for a in C.values():assert count(a[0])==len(a)
    return len(C)
def main():
    fixture()
    nc=test()
    end,a=read("H1",Path("input"),H)
    k=np.searchsorted(end,END);end,a=end[:k],a[:k]
    pin=sha256(end.astype("<i8").tobytes()+a.astype("<f8").tobytes()).hexdigest()
    assert pin=="bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3"
    t,p=daily(end-H,a[:,3]);i=cohort(t);target=t[i+1]; assert target.max()<END
    ix=(target>=int(np.datetime64("2017","s").astype(int)))&(target<END)
    f=Path("daily39/private_predictions.npz")
    assert sha256(f.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
    with np.load(f,allow_pickle=False) as g:np.testing.assert_array_equal(g["t"],target[ix])
    w=np.rint(np.log(p[i]/p[i,:1])/.0025).astype("i8")
    AA,U=encode_rows(w)
    counts=[count(a) for a in w[ix]]
    alt=np.array([k>1 for k in counts]);changes=np.any(w[ix]!=U[ix],axis=1)
    sig=np.any(AA[0][ix]!=AA[1][ix],axis=1)
    assert np.all(~changes|alt) and np.all(~sig|changes) and changes.sum()==1687 and sig.sum()==1004
    q=sorted(counts);quant=[q[(len(q)-1)*k//100] for k in (0,25,50,75,90,100)]
    print(json.dumps(dict(n=len(q),synthetic_classes=nc,single=int(sum(~alt)),alt_no_draw=int(sum(alt&~changes)),alternative=int(sum(alt)),draw_changed=int(sum(changes)),signature=int(sum(sig)),quantiles=quant)))
if __name__=="__main__":main()
