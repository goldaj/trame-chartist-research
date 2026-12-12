from pathlib import Path
import numpy as np
from hashlib import sha256
from collections import Counter
import json
from research.token_grammar.wickchoir import read
END=1640995200
START=1483228800
H=3600
PERM=(0,3,2,1,4,5)

def side(v):
    ij=sorted((i for i in range(len(v)) if v[i]>0),key=lambda i:(-v[i],i))[:2]
    return len(ij)==2 and abs(ij[1]-ij[0])==1

def parse(t,w,shuffle=False):
    idx=PERM if shuffle else range(6)
    prev=0
    n=0
    close={}
    for i,ti in enumerate(t):
        if i==0 or ti-t[i-1]!=H: n=0;prev=0
        n+=1
        if n<6:continue
        row=w[i-5:i+1]
        a,b=(side([row[j,k] for j in idx]) for k in range(2))
        u=int(a)+2*int(b)
        if prev==0 and u in (1,2):close[int(ti)]=u
        prev=u
    return close

if __name__=="__main__":
    v=[5,4,0,1,0,0]
    assert side(v) and not side([v[j] for j in PERM])
    assert sorted(v)==sorted(v[j] for j in PERM)
    x=np.arange(12)*H
    w=np.array([v+v, [0]*12],dtype=float).T
    assert parse(x[:6],w[:6])=={5*H:1}
    t,a=read('H1',Path('input'),H)
    cap=int(np.searchsorted(t,END));t,a=t[:cap],a[:cap]
    pin=sha256(t.astype('<i8').tobytes()+a.astype('<f8').tobytes()).hexdigest()
    assert pin=='bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3'
    t,a=t[t>=START],a[t>=START]
    o,hi,lo,cl=a[:,:4].T
    w=np.column_stack(((hi-np.maximum(o,cl)), (np.minimum(o,cl)-lo)))
    w=np.divide(w,(hi-lo)[:,None],out=np.zeros_like(w),where=(hi>lo)[:,None])
    d,r=parse(t,w),parse(t,w,True)
    h=len(t)//2
    assert parse(t[:h],w[:h])=={k:v for k,v in d.items() if k<t[h]}
    assert parse(t,w*2)==d
    u=d.keys()&r.keys()
    print(json.dumps(dict(hours=len(t),d=Counter(d.values()),r=Counter(r.values()),intersection=len(u),unions=len(d.keys()|r.keys()),same_side=sum(d[z]==r[z] for z in u),source=pin),sort_keys=True))
