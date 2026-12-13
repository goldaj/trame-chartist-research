import csv,gzip,hashlib,sys,json
from pathlib import Path
from datetime import datetime,timezone
import numpy as np
pins={2020:"cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532",2021:"3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70"}
pins.update({2017:"4c215e549bc5898ef52f299332baf65753384ffa19bd0163ec3b8a3eb3927c5e",2018:"5d545a64fe6358f7fad25c60086f91753318c8cff5c213f6dee929efc8eec822",2019:"0398e6c1e3989710b5354a32f1da76c6db47cc965e6c0d34a40578f799665e8c"})
ref="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
B=lambda y:int(datetime(y,1,1,tzinfo=timezone.utc).timestamp())
def verify(p,h):assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==h
def read(path,y):
    verify(path,pins[y])
    v={};prev=-1;a=[]
    with gzip.open(path,"rt") as f:
        for x in csv.DictReader(f):
            t=int(datetime.fromisoformat(x["datetime_utc"]).timestamp())
            assert B(y)<=t<B(y+1) and t>prev and t%60==0
            prev=t
            if t%180==0:a=[]
            a.append((t,float(x["open"]),float(x["close"])))
            if t%180==120 and len(a)==3 and a[0][0]==t-120:
                d=np.log(a[-1][2]/a[0][1])
                v[t+60]=float(d)
    return v
from itertools import product
from collections import Counter
import json
SYM=((1,0),(-1,0),(0,1),(0,-1))
ID=(0,1,2)
def first(w):
    x=y=s=changes=0;p=ID;prev=None;cnt=[0]*4
    for i,k in enumerate(w,1):
        a,b=SYM[k];s+=x*b-y*a;x+=a;y+=b
        ax=k//2;changes+=int(prev is not None and ax!=prev);prev=ax;cnt[k]+=1
        p=(p[1],p[0],p[2]) if ax==0 else (p[0],p[2],p[1])
        if (x,y)==(0,0):return (i,tuple(cnt),s,changes),p
    return None
def inv(p):return tuple(p.index(i) for i in range(3))
def block_color(w):
    p=ID
    for k in sorted(w):
        p=(p[1],p[0],p[2]) if k<2 else (p[0],p[2],p[1])
    return p

assert first((0,2,1,3))[1]==inv(first((2,0,3,1))[1])
def main(input_dir,ref_path):
    verify(ref_path,ref)
    with np.load(ref_path,allow_pickle=False) as g:
        use=(g["t"]>=B(2021))&(g["t"]<B(2022))
        t,y,p,q=(g[k][use] for k in ("t","y","prior","cut"))
    y=y.astype(bool);pred=q>p;err=y!=pred
    types=np.zeros(len(t),int);h=Counter();h_first=Counter();no=Counter()
    v={}
    for year in (2021,):v.update(read(Path(input_dir)/f"BTCUSD_bitstamp_1min_{year}.csv.gz",year))
    for i,o in enumerate(t-3600):
        assert o%3600==0
        a=[(v.get(int(o)-(7-j)*360-180),v.get(int(o)-(7-j)*360)) for j in range(8)]
        if any(x is None or u is None for x,u in a):no["missing"]+=1;continue
        if any(abs(x)==abs(u) for x,u in a):no["tie"]+=1;continue
        w=tuple(int(x<0) if abs(x)>abs(u) else 2+int(u<0) for x,u in a)
        r=first(w);sw=first(tuple(k^2 for k in w))
        if not r:
            assert not sw
            no["open"]+=1;continue
        k,g=r;assert sw[0][0]==k[0] and sw[1]==inv(g)
        assert block_color(w[:k[0]])==ID
        b=sum((j%2*2-1)*(z//2) for j,z in enumerate(w[:k[0]]))
        assert g==tuple((j+b)%3 for j in range(3))
        types[i]=1 if g==ID else 2
        h[str(types[i])+":"+str(k[0])]+=1
        h_first[str(types[i])+":"+str(w[0]//2)]+=1
    out=dict(n=len(t),axis_swap_verified=int(sum(types!=0)),closures_at_step=h,first_axis=h_first,no=no,splits={})
    for key,sel in (("2021",t>=B(2021)),):
        base=float((pred[sel&y].mean()+(~pred[sel&~y]).mean())/2);N=[int(sum(sel&(y==c))) for c in (0,1)]
        Z=dict(base=base,n=int(sel.sum()))
        for s,m in (("any",types>0),("identity",types==1),("cycle",types==2)):
            n=int(sum(sel&m));m=m&sel;bad=[int(sum(m&err&(y==c))) for c in (0,1)]
            Z[s]=dict(origins=n,distinct_civil_days=len(set((t[m]-3600)//86400)),errors=bad,ceiling=base+sum(bad[c]/(2*N[c]) for c in (0,1)))
        out["splits"][key]=Z
    print(json.dumps(out,indent=2))
if __name__=="__main__":main(*sys.argv[1:])
