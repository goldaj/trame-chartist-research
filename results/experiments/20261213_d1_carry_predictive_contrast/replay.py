import csv,gzip,hashlib,sys,json
from pathlib import Path
from datetime import datetime,timezone
import numpy as np
pins={2020:"cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532",2021:"3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70"}
ref="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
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
            if t%1800==0:a=[]
            a.append((t,float(x["open"]),float(x["close"])))
            if t%1800==1740 and len(a)==30 and a[0][0]==t-1740:
                d=np.log(a[-1][2]/a[0][1])
                v[t+60]=int(np.sign(d))*(2 if abs(d)>=0.003 else 1) if abs(d)>=0.001 else 0
    return v
pins.update({2017:"4c215e549bc5898ef52f299332baf65753384ffa19bd0163ec3b8a3eb3927c5e",2018:"5d545a64fe6358f7fad25c60086f91753318c8cff5c213f6dee929efc8eec822",2019:"0398e6c1e3989710b5354a32f1da76c6db47cc965e6c0d34a40578f799665e8c"})
from fractions import Fraction as F
from collections import Counter
def state(a):
    assert -3<a<3
    return next(i for i,v in enumerate((a<-2,a==-2,-2<a<0,a==0,0<a<2,a==2,a>2)) if v)
def replay(events,table,cut=False,rational=False):
    a=F(0);k=3;e=[];prev=events[0][0];reset=False
    for j,x in events:
        # Keep actual global inter-event gap; for first event from zero, gap is irrelevant.
        if cut and not reset and j>=24:
            k=3;a=F(0);reset=True
        d=max(1,j-prev)
        if rational:
            a=a/2**d+x
            o=(1 if a>0 else -1) if abs(a)>=3 else 0
            if o:a=F(0)
            k=state(a)
        else:
            o,k=table[k,min(d,2),x]
        if o and j>=24:e.append((j,o))
        prev=j
    if cut and not reset:k=3
    return k,tuple(e)
def desc(e):
    if not e:return np.array([0,0,0,24,0,24])
    return np.array([len(e),sum(o for _,o in e),e[0][1],e[0][0]-24,e[-1][1],e[-1][0]-24])
def main(input_dir,ref_path,table_path):
    verify(table_path,"b3c279d359a1fd94c5488aa9b9ebfa55e7e5ae9d7034a341ef51e81a5a67eed0")
    table={(k,d,x):(o,j) for k,d,x,o,j in json.loads(Path(table_path).read_text())["tab"]}
    verify(ref_path,ref)
    with np.load(ref_path,allow_pickle=False) as g:
        use=(g["t"]>=B(2017))&(g["t"]<B(2022))
        t,y,p,q=(g[k][use] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and np.all(np.diff(t)==86400)
    y=y.astype(bool);pred=q>p; ranks=[];features=[];peryear={}
    prev={}
    for year in range(2017,2022):
        v=read(Path(input_dir)/f"BTCUSD_bitstamp_1min_{year}.csv.gz",year)
        v.update(prev)
        prev={k:w for k,w in v.items() if k>=B(year+1)-2*86400}
        ids=np.where((t>=B(year))&(t<B(year+1)))[0]
        peryear[year]=0
        for i in ids:
            origin=int(t[i])-86400
            a=[v.get(origin-(47-j)*1800) for j in range(48)]
            if None in a:continue
            R=[(j,x) for j,x in enumerate(a[24:],24) if x]
            L=[(j,x) for j,x in enumerate(a[:24]) if x]
            if not R or not L:continue
            _,es=replay(L+R,table);_,ek=replay(L+R,table,cut=True)
            if es==ek:continue
            peryear[year]+=1;ranks.append(i)
            f=np.array([v0 for j,x in (R[:3]+[(48,0)]*3)[:3] for v0 in (x,j-24)])
            RL=[(j,x) for (j,_),(_,x) in zip(L,reversed(L))]
            _,er=replay(RL+R,table)
            features.append([f,desc(es)-desc(ek),desc(er)-desc(ek)])
    assert peryear[2021]==65
    ii=np.array(ranks);Z=np.array(features,float);assert Z.shape==(len(ii),3,6)
    train=t[ii]<B(2021);mon=t>=B(2021);test=~train
    margin=np.log(q/(1-q))-np.log(p/(1-p));assert np.isfinite(margin).all()
    yy=y[mon];base=pred[mon]
    mo=np.array([datetime.fromtimestamp(int(o-86400),timezone.utc).strftime("%Y-%m") for o in t[mon]])
    _,g=np.unique(mo,return_inverse=True)
    draws=np.random.default_rng(17).integers(0,g.max()+1,size=(1000,g.max()+1))
    def ba(x):return float((x[yy].mean()+(~x[~yy]).mean())/2)
    def score(f,b):
        rr=(f==yy)&(b!=yy);hh=(f!=yy)&(b==yy);delta=rr.astype(int)-hh.astype(int)
        W=np.stack([np.bincount(g,weights=j,minlength=g.max()+1) for j in (delta*~yy,delta*yy,~yy,yy)],axis=1)[draws].sum(axis=1)
        return dict(delta=ba(f)-ba(b),repair=int(rr.sum()),harm=int(hh.sum()),changed=int((b!=f).sum()),
            repair_weighted=float((rr[yy].mean()+rr[~yy].mean())/2),
            harm_weighted=float((hh[yy].mean()+hh[~yy].mean())/2),
            ci95=np.quantile((W[:,0]/W[:,2]+W[:,1]/W[:,3])/2,[.025,.975]).tolist())
    out=dict(arm={},comparisons={},coverage=peryear,train_n=int(train.sum()),n=int(mon.sum()),baseline=ba(base))
    preds={}
    for j,key in enumerate(("early_impulses","carry_contrast","reverse_old_order")):
        V=Z[:,j];sd=V[train].std(axis=0);ok=sd>0
        U=(V[:,ok]-V[train][:,ok].mean(axis=0))/sd[ok]
        X=U[train];z=margin[ii[train]];a0=y[ii[train]];beta=np.zeros(X.shape[1]);eye=20*np.eye(len(beta))
        for _ in range(24):
            fit=1/(1+np.exp(-np.clip(z+X@beta,-40,40)))
            beta-=np.linalg.solve((X.T*(fit*(1-fit)))@X+eye,X.T@(fit-a0)+20*beta)
        f=pred.copy();J=ii[test];f[J]=margin[J]+U[test]@beta>0
        f=f[mon];preds[key]=f
        out["arm"][key]=dict(ba=ba(f),dimensions=int(ok.sum()),**score(f,base))
    for k in ("early_impulses","reverse_old_order"):
        out["comparisons"][k]=score(preds["carry_contrast"],preds[k])
    print(json.dumps(out,indent=2))
if __name__=="__main__":main(*sys.argv[1:])
