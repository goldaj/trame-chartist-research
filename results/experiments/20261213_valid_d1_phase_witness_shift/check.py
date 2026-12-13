from pathlib import Path
from hashlib import sha256
import json
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickveto_d1 import gather
from research.token_grammar.wickchoir import read
PIN="bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3"
REF="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"

x=Path("daily39/private_predictions.npz"); assert sha256(x.read_bytes()).hexdigest()==REF
d=np.load(x); t=d["t"]
assert len(t)==1826 and t.max()<tr.END and np.all(t%tr.DAY==0)
ht,h=read("H1",Path("input"),tr.H1);i=np.searchsorted(ht,tr.END);ht,h=ht[:i],h[:i]
assert sha256(ht.astype("<i8").tobytes()+h.astype("<f8").tobytes()).hexdigest()==PIN
end=t-tr.DAY-tr.H1
u,ok=gather(ht,h,end)
from itertools import combinations
def occ(d,s):
    t=z=0
    cut=sum(d)//2
    for v,b in zip(d,s):
        if b:z+=max(0,min(v,cut-t))
        t+=v
    return z
def swap(d,s):
    wanted=occ(d,s)
    for i,j in combinations(range(len(d)),2):
        if s[i]!=s[j] or d[i]==d[j]:continue
        v=list(d)
        v[i],v[j]=v[j],v[i]
        if occ(v,s)==wanted:return v
    return d
def features(window):
    sign=list(window[:,3]>window[:,0])
    cuts=[0]+[i for i in range(1,len(sign)) if sign[i]!=sign[i-1]]+[len(sign)]
    s=[sign[i] for i in cuts[:-2]]
    d=np.diff(cuts).tolist()
    opened=d.pop()*(2*int(sign[-1])-1)
    w=swap(d,s)
    assert len(d)==len(w) and occ(d,s)==occ(w,s)
    assert all(sorted(v for v,b in zip(d,s) if b==k)==sorted(v for v,b in zip(w,s) if b==k) for k in (False,True))
    margins=[len(d)/24,sum(v for v,b in zip(d,s) if b)/24,sum(d)/24,occ(d,s)/12,opened/24]
    def order(mm):
        return [sum((i+1)*v for i,(v,b) in enumerate(zip(mm,s)) if b==k)/max(1,len(d)*sum(v for v,b in zip(mm,s) if b==k)) for k in (False,True)]
    return margins,order(d),order(w),w!=d
assert occ([3,1,1,1,1,1],[1,0,1,0,1,0])!=occ([1,1,1,1,3,1],[1,0,1,0,1,0])
assert swap([3,1,1,1,3],[1,0,1,0,1])!=[3,1,1,1,3]
g0,g1,g2,changed=zip(*map(features,u))
g0,g1,g2,changed=map(np.array,(g0,g1,g2,changed))
m=tr.month(t);adj=np.zeros(len(t),bool)
for j in np.unique(m):
    cutoff=int(j.astype("datetime64[s]").astype(int))-20*tr.DAY
    train=ok&(t<cutoff);ev=ok&(m==j)
    if train.sum()>=90:adj|=ev
def dist(v):
    bins=np.clip(np.floor(v*10).astype(int),0,9)
    return [np.bincount(bins[:,0],minlength=10),np.bincount(bins[:,1],minlength=10),np.bincount(bins[:,0]*10+bins[:,1],minlength=100)]
def compare(a,b):
    tv=[float(np.abs(x-y).sum()/(2*len(a))) for x,y in zip(dist(a),dist(b))]
    return dict(n=len(a),delta=(b-a).mean(0).tolist(),tv=tv)
x=g1[adj];w=g2[adj];o=g0[adj,-1]
assert compare(x,x[::-1])["tv"]==[0.,0.,0.]
assert np.all((0<=x)&(x<=1)) and np.all((0<=w)&(w<=1))
print(json.dumps({"all":compare(x,w),"up":compare(x[o>0],w[o>0]),"down":compare(x[o<0],w[o<0])}))
