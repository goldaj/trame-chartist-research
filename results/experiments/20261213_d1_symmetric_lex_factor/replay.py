import csv,gzip,hashlib,sys,json
from pathlib import Path
from datetime import datetime,timezone
import numpy as np
pins={2020:"cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532",2021:"3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70"}
ref="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
B=lambda y:int(datetime(y,1,1,tzinfo=timezone.utc).timestamp())
def verify(p,h):assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==h
def cert(x):
    j,k=1,0
    while j<len(x) and x[k]<=x[j]:
        k=0 if x[k]<x[j] else k+1
        j+=1
    if x[0]==1:return (len(x),1,1)
    if j<len(x):return (len(x)-j,j-k,sum(x[:j-k]))
    return (0,0,0)
assert cert([0,1,1,1,0])==(0,0,0)
assert cert([0,0,0,1,0,0,0,0])==(1,4,1)
assert cert([1,0])==(2,1,1)
def read(path,y):
    verify(path,pins[y])
    v={};prev=-1;a=[]
    with gzip.open(path,"rt") as f:
        for x in csv.DictReader(f):
            t=int(datetime.fromisoformat(x["datetime_utc"]).timestamp())
            assert B(y)<=t<B(y+1) and t>prev and t%60==0
            prev=t
            if t%10800==0:a=[]
            a.append((t,float(x["open"]),float(x["close"])))
            if t%10800==10740 and len(a)==180 and a[0][0]==t-10740:v[t+60]=(a[0][1],a[-1][2])
    return v
def features(orig,source):
    a=[source.get(orig-i*10800) for i in range(7,-1,-1)]
    if not all(a) or any(x==y for x,y in a):return
    x=[int(q>p) for p,q in a]
    counts=[0]*4
    for u,v in zip(x,x[1:]):counts[2*u+v]+=1
    return [x[0],x[-1],*counts,abs(np.log(a[-1][1]/a[0][0]))],*cert([u^x[0] for u in x])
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
    yy=y[mon];bb=base[mon];s={"n":int(mon.sum()),"baseline":ba(bb,yy),"train_eligible":int(train.sum()),"monitor_eligible":int(test.sum()),"token_train":int(sum(v[train,0]!=0)),"token_monitor":int(sum(v[test,0]!=0)),"monitor_sign_of_first_positive":int(sum(x[test,0]==1)),"arms":{}}
    for i,k in enumerate(("common","clock","factor")):
        Z=x if i==0 else np.column_stack([x,v[:,:1 if i==1 else 3]])
        sd=Z[train].std(axis=0);ok=sd>0
        U=(Z[:,ok]-Z[train][:,ok].mean(axis=0))/sd[ok]
        X=U[train];z=margin[idx[train]];a0=y[idx[train]];beta=np.zeros(X.shape[1])
        for _ in range(24):
            fit=1/(1+np.exp(-np.clip(z+X@beta,-40,40)))
            beta-=np.linalg.solve((X.T*(fit*(1-fit)))@X+20*np.eye(len(beta)),X.T@(fit-a0)+20*beta)
        nz=U[test]@beta;changed=base.copy();qq=idx[test];changed[qq]=margin[qq]+nz>0
        f=changed[mon]
        if i==0:common=f.copy()
        if i<2:clock=f.copy()
        p_repair=(f==yy)&(common!=yy);p_harm=(f!=yy)&(common==yy)
        repair=(f==yy)&(bb!=yy);harm=(f!=yy)&(bb==yy)
        d=repair.astype(int)-harm.astype(int)
        W=np.stack([np.bincount(g,weights=j,minlength=g.max()+1) for j in (d*~yy,d*yy,~yy,yy)],axis=1)[draws].sum(axis=1)
        s["arms"][k]=dict(ba=ba(f,yy),repair=int(repair.sum()),harm=int(harm.sum()),repair_vs_common=int(p_repair.sum()),harm_vs_common=int(p_harm.sum()),repair_vs_clock=int(sum((f==yy)&(clock!=yy))),harm_vs_clock=int(sum((f!=yy)&(clock==yy))),ci95=np.quantile((W[:,0]/W[:,2]+W[:,1]/W[:,3])/2,[.025,.975]).tolist())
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
