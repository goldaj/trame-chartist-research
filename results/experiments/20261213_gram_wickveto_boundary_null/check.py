from pathlib import Path
from hashlib import sha256
from itertools import combinations
from math import comb
import json
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickveto_d1 import state,boundary,gather,check
from research.token_grammar.wickchoir import read
PIN="bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3"
REF="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"

def hist(L,m,A,B,fall):
    h=np.zeros(L+1,np.int64);N=comb(L,m)
    if m<3:h[fall]=N
    else:
        for j in range(3,L+1):
            if L-j<m-3:continue
            k=max(A,j) if j<=B else fall
            h[k]+=comb(j-1,2)*comb(L-j,m-3)
    assert h.sum()==N
    return h,N

def entropy(p):
    z=p[p>0]
    return float(-sum(z*np.log2(z)))

def main():
    check()
    for m in range(7):
        a,b=hist(6,m,3,5,4);f=np.zeros(7,int)
        for t in combinations(range(1,7),m):f[t[2] if m>=3 and t[2]<=5 else 4]+=1
        np.testing.assert_array_equal(a,f)
    f=Path("daily39/private_predictions.npz");assert sha256(f.read_bytes()).hexdigest()==REF
    t=np.load(f)["t"];assert len(t)==1826 and t.max()<tr.END
    ht,h=read("H1",Path("input"),tr.H1);i=np.searchsorted(ht,tr.END);ht,h=ht[:i],h[:i]
    assert sha256(ht.astype("<i8").tobytes()+h.astype("<f8").tobytes()).hexdigest()==PIN
    origin=t-tr.DAY
    a,ok=gather(ht,h,origin);_,b=gather(ht,h,origin-7*tr.DAY)
    z,c=gather(ht,h,origin-tr.H1);_,d=gather(ht,h,origin-7*tr.DAY-tr.H1)
    orig=ok&b
    mask=orig&c&d
    support=np.zeros(len(t),bool);mo=tr.month(t)
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        if (orig&(t<start-20*tr.DAY)).sum()>=90:support|=mo==m
    mask&=support;assert mask.sum()==1706
    out=[]
    for p in (a,z):
        b,w,_=state(p[mask]);n=(b*w<0).sum(1)
        k,hit=boundary(b,w)
        U=np.zeros(25)
        for m,num in zip(*np.unique(n,return_counts=True)):
            h,N=hist(24,int(m),6,18,12);U+=num*h/N
        Q=np.bincount(k,minlength=25)
        out.append(dict(first_cut=int(Q[6]),first_cut_exact_permutation_expectation=float(U[6]),
                 real=Q[6:19].tolist(),permuted=U[6:19].tolist(),actual_entropy=entropy(Q/Q.sum()),
                 random_order_entropy=entropy(U/U.sum()),fallback=int((~hit).sum())))
    print(json.dumps(dict(n=int(mask.sum()),results=out,source_sha=PIN,origins_sha=REF)))
if __name__=="__main__":main()
