import csv,gzip,hashlib,sys,json
from pathlib import Path
from datetime import datetime,timezone
import numpy as np
pins={2020:"cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532",2021:"3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70"}
ref="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
B=lambda y:int(datetime(y,1,1,tzinfo=timezone.utc).timestamp())
def verify(p,h):assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==h
def parse(x):
    I=[1,1];M=[[1,1],[1,1]];a,b,c,d=1,2,1,2;way=age=0
    for i,(u,v) in enumerate(zip(x,x[1:]),2):
        a*=I[v];b*=sum(I);I[v]+=1
        c*=M[u][v];d*=sum(M[u]);M[u][v]+=1
        if not way and i>=4:
            way=1 if c*b>=4*a*d else -1 if a*d>=4*c*b else 0
            if way:age=len(x)-i+1
    return (way,age),float(np.log((c*b)/(a*d))),[n-1 for row in M for n in row]
assert parse(tuple(map(int,"0101011")))[0]==(1,2)
assert parse(tuple(map(int,"0101101")))[0]==(0,0)
def read(path,y):
    verify(path,pins[y])
    v={};prev=-1;a=[]
    with gzip.open(path,"rt") as f:
        for x in csv.DictReader(f):
            t=int(datetime.fromisoformat(x["datetime_utc"]).timestamp())
            assert B(y)<=t<B(y+1) and t>prev and t%60==0
            prev=t
            if t%300==0:a=[]
            a.append((t,float(x["open"]),float(x["close"])))
            if t%300==240 and len(a)==5 and a[0][0]==t-240:v[t+60]=(a[0][1],a[-1][2])
    return v
def features(orig,source):
    a=[source.get(orig-i*300) for i in range(11,-1,-1)]
    if not all(a) or any(x==y for x,y in a):return
    x=[int(q>p) for p,q in a]
    (wf,af),z,counts=parse(x)
    (wr,ar),_,_=parse(x[::-1])
    return [x[0],x[-1],*counts,abs(np.log(a[-1][1]/a[0][0])),z],wf,af,wr,ar
def ba(v,y):return float((v[y].mean()+(~v[~y]).mean())/2)
def out(t,y,p,q,a):
    base=q>p; margin=np.log(q/(1-q))-np.log(p/(1-p));assert np.isfinite(margin).all()
    mon=t>=B(2021);orig=t-3600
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
        t,y,p,q=(g[k][use] for k in ("t","y","prior","cut"))
    assert sum(t>=B(2021))==8760
    h=[features(int(o)-3600,v) for o in t]
    print(json.dumps(out(t,y.astype(bool),p,q,h),indent=2))
