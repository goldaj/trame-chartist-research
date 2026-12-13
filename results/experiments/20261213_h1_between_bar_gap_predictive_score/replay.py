from pathlib import Path
import csv,gzip,zipfile,io,sys,json,hashlib,math
from collections import Counter
from datetime import datetime,timezone
import numpy as np
B=lambda y,m=1:int(datetime(y,m,1,tzinfo=timezone.utc).timestamp())
def verify(p,s):assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==s
def cls(o,c):
    x=math.log(c/o)
    return 0 if abs(x)<.001 else (1 if x>0 else -1)*(1 if abs(x)>=.003 else 2)
def aggregate(rows,lo,hi):
    a=[];d={};prev=lo-60
    for t,o,c in rows:
        assert lo<=t<hi and t%60==0 and t>prev;prev=t
        if t%120==0:a=[]
        a.append((t,o,c))
        if t%120==60 and len(a)==2 and a[0][0]==t-60:d[t+60]=(math.log(a[0][1]),math.log(c))
    return d
STAMP={2019:"0398e6c1e3989710b5354a32f1da76c6db47cc965e6c0d34a40578f799665e8c",2020:"cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532",2021:"3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70"}
def token(b,g):
    s=r=0.
    for j,(x,z) in enumerate(zip(b,g)):
        s+=x;r+=x+z
        if s*r<0 and abs(s)>=.0001 and abs(r)>=.0001:
            return j,(1 if r>0 else -1)
    return None
assert token([.001],[0]) is None and token([.001],[-.002])==(0,-1)

STAMP.update({2017:"4c215e549bc5898ef52f299332baf65753384ffa19bd0163ec3b8a3eb3927c5e",2018:"5d545a64fe6358f7fad25c60086f91753318c8cff5c213f6dee929efc8eec822"})
def main(stamps,ref):
    verify(ref,"ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546")
    with np.load(ref,allow_pickle=False) as g:
        use=(g["t"]>=B(2017))&(g["t"]<B(2022))
        t,y,p,q=(g[k][use] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and np.all(np.diff(t[t>=B(2021)])==3600)
    y=y.astype(bool);pred=q>p;idx=[];feats=[];common=0;counts=[0,0,0]
    for year in range(2017,2022):
        f=Path(stamps)/f"BTCUSD_bitstamp_1min_{year}.csv.gz";verify(f,STAMP[year])
        with gzip.open(f,"rt") as src:
            S=aggregate(((int(datetime.fromisoformat(r["datetime_utc"]).timestamp()),float(r["open"]),float(r["close"])) for r in csv.DictReader(src)),B(year),B(year+1))
        for i in np.flatnonzero((t>=B(year))&(t<B(year+1))):
            o=int(t[i])-3600;assert o%3600==0
            a=[S.get(o-(24-j)*120) for j in range(25)]
            if None in a:continue
            common+=1
            b=np.array([v-u for u,v in a[1:]],float)
            J=np.array([a[j][0]-a[j-1][1] for j in range(1,len(a))],float)
            rotated=np.roll(J,1)
            assert abs(b.sum()+J.sum()-(a[-1][1]-a[0][1]))<1e-12
            x,r=token(b,J),token(b,rotated)
            if year==2021:
                counts[0]+=int(x is not None);counts[1]+=int(r is not None);counts[2]+=int(x is not None and r is not None)
            if not (x or r):continue
            b0=next(((j,1 if e>0 else -1) for j,e in enumerate(np.cumsum(b)) if abs(e)>=.0001),None)
            idx.append(i);feats.append([x or (24,0),r or (24,0),b0 or (24,0)])
    assert counts==[5246,5275,4585]
    idx=np.array(idx);Z=np.array(feats,float);train=t[idx]<B(2021);test=~train;mon=t>=B(2021)
    assert int(mon.sum())==8760 and int(test.sum())==5936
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
    out=dict(arm={},comparisons={},common=common,train_n=int(train.sum()),test_n=int(test.sum()),n=int(mon.sum()),baseline=ba(base))
    preds={}
    for j,key in enumerate(("real_order","rotated_order","body_only")):
        V=Z[:,j];sd=V[train].std(axis=0);ok=sd>0
        U=(V[:,ok]-V[train][:,ok].mean(axis=0))/sd[ok]
        X=U[train];z=margin[idx[train]];a0=y[idx[train]];beta=np.zeros(X.shape[1]);eye=20*np.eye(len(beta))
        for _ in range(24):
            fit=1/(1+np.exp(-np.clip(z+X@beta,-40,40)))
            beta-=np.linalg.solve((X.T*(fit*(1-fit)))@X+eye,X.T@(fit-a0)+20*beta)
        f=pred.copy();J=idx[test];f[J]=margin[J]+U[test]@beta>0
        f=f[mon];preds[key]=f
        out["arm"][key]=dict(ba=ba(f),dimensions=int(ok.sum()),**score(f,base))
    for k in ("rotated_order","body_only"):
        out["comparisons"][k]=score(preds["real_order"],preds[k])
    print(json.dumps(out,indent=2))
if __name__=="__main__":main(*sys.argv[1:])
