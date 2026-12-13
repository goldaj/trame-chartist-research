import csv, zipfile, hashlib, sys, json, bisect
from datetime import datetime,timezone
from pathlib import Path
from xml.etree import ElementTree as ET
import numpy as np
B=lambda y:int(datetime(y,1,1,tzinfo=timezone.utc).timestamp())
H=3600;D=24*H
def verify(f,s):assert hashlib.sha256(Path(f).read_bytes()).hexdigest()==s
sha={2020:"59444366e710574c87cce249192d24dcb688915df77533757d0786e6f3cc9736",2021:"879fb2f5bb2f0cee08971ba17fd2e98f304342c64622ce2ecad267a40ad430ef"}
T=lambda s:int(datetime.fromisoformat(s).replace(tzinfo=timezone.utc).timestamp())
def rates(folder):
    d=[]
    for y in (2020,2021):
        p=Path(folder)/f"yield-{y}.xml";verify(p,sha[y])
        for node in ET.parse(p).getroot().findall(".//{http://schemas.microsoft.com/ado/2007/08/dataservices/metadata}properties"):
            x={k.tag.split("}")[-1]:k.text for k in node}
            t=T(x["NEW_DATE"]);rt=x["BC_10YEAR"]
            assert B(y)<=t<B(y+1)
            if rt is not None:d.append((t,float(rt)))
    d=sorted(d);assert len(d)==len(dict(d)) and len(d)>400
    a=[t+D+6*H for t,_ in d];s=[None]
    breakdate=T("2021-12-06")
    for (t,x),(u,z) in zip(d,d[1:]):
        s.append(100*(z-x) if not t<breakdate<=u and 0<u-t<=5*D else None)
    return a,s
def gold(folder):
    Z={};rejected=0
    for y,m in [(2020,k) for k in range(9,13)]+[(2021,k) for k in range(1,13)]:
        path=Path(folder)/f"PAXGUSDT-1h-{y}-{m:02d}.zip"
        pin=Path(str(path)+".CHECKSUM").read_text().split()[0];verify(path,pin)
        lo=T(f"{y}-{m:02d}-01");hi=T(f"{y}-{m+1:02d}-01") if m<12 else B(y+1)
        with zipfile.ZipFile(path) as a:
            assert len(a.namelist())==1
            prev=-1
            for row in csv.reader(a.read(a.namelist()[0]).decode().splitlines()):
                if row[0]=="open_time":continue
                t=int(row[0]);assert lo*1000<=t<hi*1000 and t>prev
                prev=t
                if t%(H*1000) or int(row[6])!=t+H*1000-1:
                    rejected+=1;continue
                key=t//1000+H;assert key not in Z
                Z[key]=float(row[4]);assert Z[key]>0
    return Z,rejected
def features(orig,a,s,z):
    i=bisect.bisect_right(a,orig)-1
    if i<2 or orig-a[i]>=4*D or s[i] is None or s[i-1] is None:return
    g=z.get(orig-H);older=z.get(orig-25*H)
    if g is None or older is None:return
    g=np.log(g/older)
    return [(orig-a[i])/H,g,s[i],g*s[i],g*s[i-1]]
def ba(v,y):return float((v[y].mean()+(~v[~y]).mean())/2)
def out(t,y,p,q,a):
    base=q>p; margin=np.log(q/(1-q))-np.log(p/(1-p));assert np.isfinite(margin).all()
    mon=t>=B(2021);orig=t-3600
    idx=np.array([i for i in range(len(t)) if a[i] is not None],int)
    train=~mon[idx];test=~train;x=np.array([a[i] for i in idx],float)
    mo=np.array([datetime.fromtimestamp(int(o),timezone.utc).strftime("%Y-%m") for o in orig[mon]])
    _,g=np.unique(mo,return_inverse=True)
    draws=np.random.default_rng(17).integers(0,g.max()+1,size=(1000,g.max()+1))
    yy=y[mon];bb=base[mon];s={"n":int(mon.sum()),"baseline":ba(bb,yy),"train_eligible":int(train.sum()),"monitor_eligible":int(test.sum()),"arms":{}}
    for k,columns in {"paxg":[0,1],"nominal":[0,2],"additive":[0,1,2],"interaction":[0,1,2,3],"delayed_interaction":[0,1,2,4]}.items():
        Z=x[:,columns]
        sd=Z[train].std(axis=0);ok=sd>0
        U=(Z[:,ok]-Z[train][:,ok].mean(axis=0))/sd[ok]
        X=U[train];z=margin[idx[train]];a0=y[idx[train]];beta=np.zeros(X.shape[1])
        for _ in range(24):
            fit=1/(1+np.exp(-np.clip(z+X@beta,-40,40)))
            beta-=np.linalg.solve((X.T*(fit*(1-fit)))@X+20*np.eye(len(beta)),X.T@(fit-a0)+20*beta)
        nz=U[test]@beta;changed=base.copy();qq=idx[test];changed[qq]=margin[qq]+nz>0
        f=changed[mon];repair=(f==yy)&(bb!=yy);harm=(f!=yy)&(bb==yy)
        d=repair.astype(int)-harm.astype(int)
        W=np.stack([np.bincount(g,weights=j,minlength=g.max()+1) for j in (d*~yy,d*yy,~yy,yy)],axis=1)[draws].sum(axis=1)
        s["arms"][k]=dict(ba=ba(f,yy),repair=int(repair.sum()),harm=int(harm.sum()),ci95=np.quantile((W[:,0]/W[:,2]+W[:,1]/W[:,3])/2,[.025,.975]).tolist())
    return s
if __name__=="__main__":
    a,s=rates(sys.argv[1]);z,rejected=gold(sys.argv[2])
    verify(sys.argv[3],"ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546")
    with np.load(sys.argv[3],allow_pickle=False) as g:
        use=(g["t"]>=B(2020))&(g["t"]<B(2022))
        t,y,p,q=(g[k][use] for k in ("t","y","prior","cut"))
    assert sum(t>=B(2021))==8760
    vals=[features(int(o)-H,a,s,z) for o in t]
    print(json.dumps(dict(gold_rejected=rejected,**out(t,y.astype(bool),p,q,vals)),indent=2))
