import csv,gzip,hashlib,sys,json
from pathlib import Path
from datetime import datetime,timezone
import numpy as np
pins={2020:"cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532",2021:"3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70"}
ref="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
B=lambda y:int(datetime(y,1,1,tzinfo=timezone.utc).timestamp())
def verify(p,h):assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==h
def clip(x):return max(-2,min(2,x))
def fold(w):
    s=0;nodes=[];token=None
    for i,x in enumerate(w,1):
        s=clip(s+x);n=1
        while nodes and nodes[-1][0]==n:
            x=clip(nodes.pop()[1]+x);n*=2
        nodes.append((n,x))
        t=0
        for _,z in nodes:t=clip(t+z)
        if i>=3 and s*t<0 and token is None:token=(1 if s>0 else -1,i)
    return sum(w)-s,sum(w)-t,token
assert fold([2,2,1,-2,-1])==(3,2,None)
assert fold([2,1,2,-2,-1])==(3,1,(-1,5))
def read(path,y):
    verify(path,pins[y])
    v={};prev=-1;a=[]
    with gzip.open(path,"rt") as f:
        for x in csv.DictReader(f):
            t=int(datetime.fromisoformat(x["datetime_utc"]).timestamp())
            assert B(y)<=t<B(y+1) and t>prev and t%60==0
            prev=t
            if t%14400==0:a=[]
            a.append((t,float(x["open"]),float(x["close"])))
            if t%14400==14340 and len(a)==240 and a[0][0]==t-14340:v[t+60]=(a[0][1],a[-1][2])
    return v
def features(orig,source):
    a=[source.get(orig-i*14400) for i in range(5,-1,-1)]
    if not all(a):return
    w=[int(np.sign(r))*(2 if abs(r)>=.01 else 1) if abs(r)>=.002 else 0 for o,c in a for r in [np.log(c/o)]]
    x,y,f=fold(w);_,_,r=fold(w[::-1])
    ff=(f[0],6-f[1]) if f else (0,0)
    rr=(r[0],6-r[1]) if r else (0,0)
    return [w.count(k) for k in (-2,-1,0,1,2)]+[w[0],w[-1],x,y],*ff,*rr
def ba(v,y):return float((v[y].mean()+(~v[~y]).mean())/2)
def out(t,y,p,q,a):
    base=q>p; margin=np.log(q/(1-q))-np.log(p/(1-p));assert np.isfinite(margin).all()
    mon=t>=B(2021);orig=t-86400
    idx=np.array([i for i in range(len(t)) if a[i] is not None])
    train=~mon[idx];test=~train;x=np.array([a[i][0] for i in idx],float)
    v=np.array([a[i][1:] for i in idx],float)
    mo=np.array([datetime.fromtimestamp(int(o),timezone.utc).strftime("%Y-%m") for o in orig[mon]])
    _,g=np.unique(mo,return_inverse=True)
    draws=np.random.default_rng(17).integers(0,g.max()+1,size=(1000,g.max()+1))
    yy=y[mon];bb=base[mon];s={"n":int(mon.sum()),"baseline":ba(bb,yy),"train_eligible":int(train.sum()),"monitor_eligible":int(test.sum()),"token_train":[int(sum(v[train,2*i]!=0)) for i in (0,1)],"token_monitor":[int(sum(v[test,2*i]!=0)) for i in (0,1)],"arms":{}}
    for i,k in enumerate(("common","forward","reversed")):
        Z=x if i==0 else np.column_stack([x,v[:,2*(i-1):2*i]])
        sd=Z[train].std(axis=0);ok=sd>0
        U=(Z[:,ok]-Z[train][:,ok].mean(axis=0))/sd[ok]
        X=U[train];z=margin[idx[train]];a0=y[idx[train]];beta=np.zeros(X.shape[1])
        for _ in range(24):
            fit=1/(1+np.exp(-np.clip(z+X@beta,-40,40)))
            beta-=np.linalg.solve((X.T*(fit*(1-fit)))@X+20*np.eye(len(beta)),X.T@(fit-a0)+20*beta)
        nz=U[test]@beta;changed=base.copy();qq=idx[test];changed[qq]=margin[qq]+nz>0
        f=changed[mon]
        if i==0:common=f.copy()
        p_repair=(f==yy)&(common!=yy);p_harm=(f!=yy)&(common==yy)
        repair=(f==yy)&(bb!=yy);harm=(f!=yy)&(bb==yy)
        d=repair.astype(int)-harm.astype(int)
        W=np.stack([np.bincount(g,weights=j,minlength=g.max()+1) for j in (d*~yy,d*yy,~yy,yy)],axis=1)[draws].sum(axis=1)
        s["arms"][k]=dict(ba=ba(f,yy),repair=int(repair.sum()),harm=int(harm.sum()),repair_vs_common=int(p_repair.sum()),harm_vs_common=int(p_harm.sum()),ci95=np.quantile((W[:,0]/W[:,2]+W[:,1]/W[:,3])/2,[.025,.975]).tolist())
    return s
if __name__=="__main__":
    v={}
    for year in (2020,2021):v.update(read(Path(sys.argv[1])/f"BTCUSD_bitstamp_1min_{year}.csv.gz",year))
    verify(sys.argv[2],ref)
    with np.load(sys.argv[2],allow_pickle=False) as g:
        use=(g["t"]>=B(2020))&(g["t"]<B(2022))
        t,y,p,q=(g[k][use] for k in ("t","y","prior","additive"))
    assert sum(t>=B(2021))==365
    h=[features(int(o)-86400,v) for o in t]
    print(json.dumps(out(t,y.astype(bool),p,q,h),indent=2))
