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
        use=(g["t"]>=B(2017))&(g["t"]<B(2022))
        t,y,p,q=(g[k][use] for k in ("t","y","prior","cut"))
    y=y.astype(bool);pred=q>p;err=y!=pred

    types=np.zeros(len(t),int);idx=[];F=[]
    for year in range(2017,2022):
        v=read(Path(input_dir)/f"BTCUSD_bitstamp_1min_{year}.csv.gz",year)
        ids=np.where((t>=B(year))&(t<B(year+1)))[0]
        for i in ids:
            o=int(t[i])-3600;assert o%3600==0
            a=[(v.get(o-(7-j)*360-180),v.get(o-(7-j)*360)) for j in range(8)]
            if any(x is None or u is None for x,u in a):continue
            if any(abs(x)==abs(u) for x,u in a):continue
            w=tuple(int(x<0) if abs(x)>abs(u) else 2+int(u<0) for x,u in a)
            r=first(w)
            if not r:continue
            k,g=r;l=k[0]
            b=sum((j%2*2-1)*(z//2) for j,z in enumerate(w[:l]))
            assert g==tuple((j+b)%3 for j in range(3))
            types[i]=1 if g==ID else 2
            if l==2:continue
            assert l in (4,6,8)
            f=[(l,0),(l,float(g!=ID)),(l,max(map(abs,a[l-1])))]
            idx.append(i);F.append(f)
    active=t>=B(2021)
    assert sum(types[active]>0)==3659 and sum(types[active]==2)==579
    idx=np.array(idx);Z=np.array(F,float);train=t[idx]<B(2021);test=~train;mon=active
    assert int(mon.sum())==8760 and int(test.sum())==1366
    y0=y[mon];base=pred[mon]
    margin=np.log(q/(1-q))-np.log(p/(1-p));assert np.isfinite(margin).all()
    mo=np.array([datetime.fromtimestamp(int(o-3600),timezone.utc).strftime("%Y-%m") for o in t[mon]])
    _,g=np.unique(mo,return_inverse=True)
    draws=np.random.default_rng(17).integers(0,g.max()+1,size=(1000,g.max()+1))
    def ba(x):return float((x[y0].mean()+(~x[~y0]).mean())/2)
    def score(f,b):
        rr=(f==y0)&(b!=y0);hh=(f!=y0)&(b==y0);delta=rr.astype(int)-hh.astype(int)
        W=np.stack([np.bincount(g,weights=j,minlength=g.max()+1) for j in (delta*~y0,delta*y0,~y0,y0)],axis=1)[draws].sum(axis=1)
        return dict(delta=ba(f)-ba(b),repair=int(rr.sum()),harm=int(hh.sum()),changed=int((b!=f).sum()),
            ci95=np.quantile((W[:,0]/W[:,2]+W[:,1]/W[:,3])/2,[.025,.975]).tolist())
    out=dict(arm={},comparisons={},closures=int(sum(types[mon]>0)),train_n=int(train.sum()),test_n=int(test.sum()),n=int(mon.sum()),baseline=ba(base))
    preds={}
    for j,key in enumerate(("duration","cycle","amplitude")):
        V=Z[:,j];sd=V[train].std(axis=0);ok=sd>0
        U=(V[:,ok]-V[train][:,ok].mean(axis=0))/sd[ok]
        X=U[train];z=margin[idx[train]];a0=y[idx[train]];beta=np.zeros(X.shape[1]);eye=20*np.eye(len(beta))
        for _ in range(24):
            fit=1/(1+np.exp(-np.clip(z+X@beta,-40,40)))
            beta-=np.linalg.solve((X.T*(fit*(1-fit)))@X+eye,X.T@(fit-a0)+20*beta)
        f=pred.copy();J=idx[test];f[J]=margin[J]+U[test]@beta>0
        f=f[mon];preds[key]=f
        out["arm"][key]=dict(ba=ba(f),dimensions=int(ok.sum()),**score(f,base))
    for k in ("duration","amplitude"):
        out["comparisons"][k]=score(preds["cycle"],preds[k])
    print(json.dumps(out,indent=2))
if __name__=="__main__":main(*sys.argv[1:])
