from itertools import product
from collections import Counter
import json
def vocab(w,k):
    return {w[j:j+n] for n in range(1,k+1) for j in range(len(w)-n+1)}
def choose(w,D):
    return max([k for k in range(1,min(6,len(w))+1) if w[:k] in D],default=1)
def greedy(w,D):
    i=0;out=[]
    while i<len(w):
        j=i+choose(w[i:],D);out.append((i,j,w[i:j]));i=j
    return out
def online(w,D,ext):
    out=[];i=0
    for t in range(1,len(w)+1):
        while i<t:
            z=w[i:t]
            if z in ext:break
            j=i+choose(z,D);out.append(((i,j,w[i:j]),t,False));i=j
    for e in greedy(w[i:],D):
        a,b,v=e
        out.append(((a+i,b+i,v),len(w),True))
    return out
from pathlib import Path
from hashlib import sha256
import numpy as np
from research.s3r_d1.compass_d1 import daily,cohort,DAY,END
from research.token_grammar.wickchoir import read
def main():
    H=3600
    end,a=read("H1",Path("input"),H)
    k=np.searchsorted(end,END);end,a=end[:k],a[:k]
    assert sha256(end.astype("<i8").tobytes()+a.astype("<f8").tobytes()).hexdigest()=="bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3"
    t,p=daily(end-H,a[:,3]);i=cohort(t);target=t[i+1]; assert target.max()<END
    m=(target>=int(np.datetime64("2017","s").astype(int)))&(target<END)
    f=Path("daily39/private_predictions.npz")
    assert sha256(f.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
    with np.load(f,allow_pickle=False) as g:np.testing.assert_array_equal(g["t"],target[m])
    w=np.sign(np.diff(np.c_[np.r_[p[0,0],p[:-1,-1]],p],axis=1)).astype("i8")
    T=Counter();L=Counter()
    ref=(0,)*6
    D=vocab(ref,6);ext={z[:-1] for z in D if len(z)>1}
    q=(0,0,1,1,1,1);z=(0,0,1,2,2,2)
    assert [v for v in online(q,D,ext) if v[1]<=3]==[v for v in online(z,D,ext) if v[1]<=3]
    for j in i[m]:
        assert t[j]-t[j-2]==2*DAY
        ref,x=tuple(w[j-1]),tuple(w[j])
        D=vocab(ref,6);ext={z[:-1] for z in D if len(z)>1}
        out=greedy(x,D);det=online(x,D,ext);assert [v for v,_,_ in det]==out
        finals={e[1] for e in out};affected=False
        for hour in range(1,24):
            early=[v for v,t,c in det if t<=hour and not c]
            assert early==out[:len(early)]
            assert early==[v for v,t,c in online(x[:hour],D,ext) if not c]
            extra={e[1] for e in greedy(x[:hour],D)}-finals
            T["premature"]+=len(extra);T["prefix_hit"]+=bool(extra);affected|=bool(extra)
            T["prefixes"]+=1
        T["days"]+=1;T["days_affected"]+=affected
        T["flush_days"]+=any(c for v,e,c in det)
        for v,e,c in det:
            L[e-v[1]]+=1
            T["tokens"]+=1;T["flush"]+=c;T["known_before_midnight"]+=e<24
            T["known_midnight_not_flush"]+=e==24 and not c
    assert abs(T["tokens"]/(T["days"]*24)-.24673694779116467)<1e-12
    print(json.dumps(dict(metrics=T,delay=L)))
if __name__=="__main__":main()
