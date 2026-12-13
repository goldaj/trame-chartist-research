from itertools import product, permutations, combinations
from functools import lru_cache
import json

def helpers(n):
    edges=list(combinations(range(n),2))
    loc={e:i for i,e in enumerate(edges)}
    def bit(i,j):
        return 1<<(2*loc[tuple(sorted((i,j)))]+int(i>j))
    cyc=[]
    for k in range(3,n+1):
        for S in combinations(range(n),k):
            for rest in permutations(S[1:]):
                P=(S[0],)+rest
                cyc.append(sum(bit(i,j) for i,j in zip(P,P[1:]+P[:1])))
    def via_cycles(m):
        present=[c for c in cyc if m&c==c]
        if not present:return (False,False)
        shared=present[0]
        for c in present[1:]:shared &= c
        return (True, shared==0)
    @lru_cache(maxsize=None)
    def via_graph(m):
        adj=[[] for _ in range(n)]
        deg=[0]*n
        for i,j in permutations(range(n),2):
            if bit(i,j)&m:
                adj[i].append(j);deg[j]+=1
        ready=[i for i in range(n) if deg[i]==0]
        count=0
        while ready:
            i=ready.pop(); count+=1
            for j in adj[i]:
                deg[j]-=1
                if deg[j]==0:ready.append(j)
        return count<n
    def check(m):
        val=via_cycles(m)
        assert val==(via_graph(m),via_graph(m) and all(via_graph(m^(1<<k)) for k in range(2*len(edges)) if m&(1<<k)))
        return val
    def masks(w):
        count=[0]*len(edges)
        m=0
        for a,b in zip(w,w[1:]):
            if a!=b:
                i=loc[tuple(sorted((a,b)))]; count[i]+=1 if a<b else -1
                m &= ~(3<<(2*i))
                if count[i]!=0:m |= 1<<(2*i+int(count[i]<0))
            yield m
    return edges,masks,check

import csv
import gzip
import math
from datetime import datetime
from pathlib import Path
from hashlib import sha256
import sys
import numpy as np

def analyze(minute,cutfile):
    START=1483228800;END=1640995200
    assert sha256(Path(minute).read_bytes()).hexdigest()=="9aea4b2e9717020142424f99cedca5fdda284c00a9ea2f44b1455338d53cf5f8"
    assert sha256(Path(cutfile).read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
    with np.load(cutfile,allow_pickle=False) as z:
        select=(z["t"]>=START)&(z["t"]<END)
        t,y,p,q=[z[k][select] for k in ("t","y","prior","additive")]
    y=y.astype(bool); correct=(q>p)==y
    assert len(t)==1826 and (np.diff(t)==86400).all() and (t%86400==0).all()
    pairs,masks,check=helpers(5)
    loc={e:i for i,e in enumerate(pairs)}
    @lru_cache(maxsize=None)
    def first(w):
        raw=seen=0
        a=b=c=0
        for k,((u,v),m) in enumerate(zip(zip(w,w[1:]),masks(w)),2):
            if u!=v:
                j=loc[tuple(sorted((u,v)))]
                if not seen&(1<<j):
                    seen |= 1<<j
                    raw |= 1<<(2*j+int(u>v))
            anycycle, robust=check(m)
            if not a and anycycle:a=k
            if not b and robust:b=k
            if not c and check(raw)[1]:c=k
        return a,b,c
    assert first((0,1,2,0,3,4,0))==(4,7,7)
    a={}
    prev=0
    with gzip.open(minute,"rt") as f:
        rd=csv.reader(f)
        assert next(rd)[:6]==["datetime_utc","open","high","low","close","volume"]
        for row in rd:
            ts=int(datetime.fromisoformat(row[0]).timestamp())+3600
            if ts>=END:break
            assert row[0].endswith("+00:00") and ts%3600==0 and ts>prev
            prev=ts
            o,c,v=map(float,(row[1],row[4],row[5]))
            r=math.log(c/o) if v else 0
            a[ts]=0 if r<-.005 else 1 if r<0 else 4 if r>.005 else 3 if r>0 else 2
    perm=[0,2,4,6,8,10,1,3,5,7,9,11]; x=np.zeros((len(t),4),int); ok=np.zeros(len(t),bool)
    for i,end in enumerate(t-86400-3600):
        w=tuple(a.get(u,-1) for u in range(int(end)-39600,int(end)+1,3600))
        if -1 not in w:
            ok[i]=True
            x[i,:3]=first(w)
            x[i,3]=first(tuple(w[j] for j in perm))[1]
    weight=np.where(y,.5/y.sum(),.5/(~y).sum())
    out=dict(n=len(t),complete=int(ok.sum()),twin=100*float(weight@correct))
    for j,k in enumerate(("cycle","net","first_direction","permuted")):
        sel=x[:,j]>0
        out[k]=dict(count=int(sel.sum()),ceiling_pct=100*float(weight@(correct|sel)),
                    errors_by_class=[int((sel&~correct&(y==c)).sum()) for c in (0,1)])
    out["net_only_vs_first"]=int(((x[:,1]>0)&(x[:,2]==0)).sum())
    out["first_only_vs_net"]=int(((x[:,2]>0)&(x[:,1]==0)).sum())
    return out

if __name__=="__main__":
    print(json.dumps(analyze(*sys.argv[1:]),indent=2))
