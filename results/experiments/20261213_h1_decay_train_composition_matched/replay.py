import csv,gzip,hashlib,sys,json
from pathlib import Path
from datetime import datetime,timezone
import numpy as np
pins={2020:"cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532",2021:"3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70"}
ref="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
B=lambda y:int(datetime(y,1,1,tzinfo=timezone.utc).timestamp())
pins.update({2017:"4c215e549bc5898ef52f299332baf65753384ffa19bd0163ec3b8a3eb3927c5e",2018:"5d545a64fe6358f7fad25c60086f91753318c8cff5c213f6dee929efc8eec822",2019:"0398e6c1e3989710b5354a32f1da76c6db47cc965e6c0d34a40578f799665e8c"})
def verify(p,h):assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==h
def first(events,regular=False):
    a=0;c=1;prev=events[0][0]
    for j,x in events:
        k=int(j!=prev) if regular else j-prev
        c*=2**k;a+=x*c
        if abs(a)>=3*c:return (1 if a>0 else -1,29-j)
        prev=j
    return (0,0)
assert first([(0,2),(1,2)])[0]==1
assert first([(0,2),(2,2)])[0]==0 and first([(0,2),(2,2)],True)[0]==1
def read(path,y):
    verify(path,pins[y])
    v={};prev=-1
    with gzip.open(path,"rt") as f:
        for x in csv.DictReader(f):
            t=int(datetime.fromisoformat(x["datetime_utc"]).timestamp())
            assert B(y)<=t<B(y+1) and t>prev and t%60==0
            prev=t
            d=np.log(float(x["close"])/float(x["open"]))
            v[t+60]=int(np.sign(d))*(2 if abs(d)>=0.0003 else 1) if abs(d)>=0.0001 else 0
    return v
def features(orig,source):
    a=[source.get(orig-i*60) for i in range(29,-1,-1)]
    if any(v is None for v in a):return
    s=[(i,x) for i,x in enumerate(a) if x]
    if not s:return
    q=[x for _,x in s]
    info=[q.count(x) for x in (-2,-1,1,2)]+[s[-1][0]-s[0][0],q[0],q[-1]]
    return info,*first(s),*first(s,True)
def ba(v,y):return float((v[y].mean()+(~v[~y]).mean())/2)
def out(t,y,p,q,a,l2=20):
    base=q>p; margin=np.log(q/(1-q))-np.log(p/(1-p));assert np.isfinite(margin).all()
    mon=t>=B(2021);orig=t-3600
    idx=np.array([i for i in range(len(t)) if a[i] is not None])
    train=~mon[idx];test=~train;x=np.array([a[i][0] for i in idx],float)
    v=np.array([a[i][1:] for i in idx],float)
    mo=np.array([datetime.fromtimestamp(int(o),timezone.utc).strftime("%Y-%m") for o in orig[mon]])
    _,g=np.unique(mo,return_inverse=True)
    draws=np.random.default_rng(17).integers(0,g.max()+1,size=(1000,g.max()+1))
    yy=y[mon];bb=base[mon];s={"n":int(mon.sum()),"baseline":ba(bb,yy),"train_eligible":int(train.sum()),"monitor_eligible":int(test.sum()),"token_train":[int(sum(v[train,2*i]!=0)) for i in (0,1)],"token_monitor":[int(sum(v[test,2*i]!=0)) for i in (0,1)],"arms":{}}
    for i,k in enumerate(("common","real_age","constant_age")):
        Z=x if i==0 else np.column_stack([x,v[:,2*(i-1):2*i]])
        sd=Z[train].std(axis=0);ok=sd>0
        U=(Z[:,ok]-Z[train][:,ok].mean(axis=0))/sd[ok]
        X=U[train];z=margin[idx[train]];a0=y[idx[train]];beta=np.zeros(X.shape[1])
        for _ in range(24):
            fit=1/(1+np.exp(-np.clip(z+X@beta,-40,40)))
            beta-=np.linalg.solve((X.T*(fit*(1-fit)))@X+l2*np.eye(len(beta)),X.T@(fit-a0)+l2*beta)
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
    for year in (2017,2018,2019,2020,2021):v.update(read(Path(sys.argv[1])/f"BTCUSD_bitstamp_1min_{year}.csv.gz",year))
    verify(sys.argv[2],ref)
    with np.load(sys.argv[2],allow_pickle=False) as g:
        use=(g["t"]>=B(2017))&(g["t"]<B(2022))
        t,y,p,q=(g[k][use] for k in ("t","y","prior","cut"))
    assert sum(t>=B(2021))==8760
    h=[features(int(o)-3600,v) for o in t]
    sel=t>=B(2020)
    short=out(t[sel],y[sel].astype(bool),p[sel],q[sel],[a if int(z)-3600-29*60>B(2020) else None for a,k,z in zip(h,sel,t) if k])
    assert [(a["repair"],a["harm"]) for a in short["arms"].values()]==[(378,409),(390,408),(389,402)]
    tran=[np.array([i for i in range(len(t)) if B(year)<=t[i]<B(year+1) and int(t[i])-3600-29*60>B(year) and h[i] is not None]) for year in range(2017,2021)]
    m=4*(min(map(len,tran))//4);assert m>8500
    annual=[v[np.arange(m)*len(v)//m] for v in tran]
    mix_m=np.sort(np.concatenate([v[::4] for v in annual]))
    mix_4m=np.sort(np.concatenate(annual))
    monitor=np.where(t>=B(2021))[0]
    assert len(mix_m)==m and len(mix_4m)==4*m and set(mix_m).issubset(mix_4m)
    result={}
    for name,ids in list(zip(map(str,range(2017,2021)),annual))+[("mix_m",mix_m),("mix_4m",mix_4m)]:
        use=np.r_[ids,monitor]
        q0=out(t[use],y[use].astype(bool),p[use],q[use],[h[i] for i in use],l2=20*len(ids)/m)
        assert q0["train_eligible"]==len(ids) and q0["n"]==8760 and q0["baseline"]==short["baseline"]
        result[name]=q0
    print(json.dumps({"m":m,"availability":[len(v) for v in tran],"arms":result},indent=2))
