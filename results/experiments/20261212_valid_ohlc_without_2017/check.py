import csv, io, json, zipfile
from decimal import Decimal as D
from datetime import datetime, timezone
from pathlib import Path
from hashlib import sha256
import numpy as np
from scipy.special import expit,logit
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler

H=3600
END=1640995200

def minute(o,h,l,c,v):
    assert 0<l<=min(o,c)<=max(o,c)<=h and v>=0
    if v==0:return [0,0,0,0,0,1]+[0]*8
    if l==h:return [0,0,0,0,1,0]+[0]*8
    a,b=float((o-l)/(h-l)),float((c-l)/(h-l))
    return [b-a,1,int(o in (l,h)),int(c in (l,h)),0,0,a,b,a*a,b*b,
            int(o==l and c==l),int(o==h and c==h),int(o==l and c==h),int(o==h and c==l)]

def featurize(g,o):
    z=[]
    for end in (o-60,o-60-H):
        for w in (5,20):
            keys=list(range(int(end)-60*(w-1),int(end)+1,60))
            if any(k not in g for k in keys):return None
            assert max(keys)<=o-60
            z.append(np.mean([g[k] for k in keys],axis=0))
    a=np.concatenate([x[:6] for x in z[:2]])
    return np.array([a,np.r_[a,z[0][6:10],z[1][6:10]],
                     np.r_[a,z[0][10:14],z[1][10:14]],np.r_[a,z[2][10:14],z[3][10:14]]],dtype=object)

def hm(yr,m):
    return int(datetime(yr,m,1,tzinfo=timezone.utc).timestamp())

def source(yr):
    p=Path(f"binance_minute_5/BTCUSDT-1m-{yr}-11.zip")
    raw=p.read_bytes()
    assert sha256(raw).hexdigest()==Path(str(p)+".CHECKSUM").read_text().split()[0].lower()
    g={}
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        assert len(z.namelist())==1
        for line in csv.reader(io.StringIO(z.read(z.namelist()[0]).decode())):
            t=int(line[0]); end=int(line[6]); assert hm(yr,11)*1000<=t<hm(yr,12)*1000 and end==t+59999 and t%60000==0
            k=t//1000+60
            assert k not in g
            g[k]=minute(*map(D,line[1:6]))
    return g

def score(t,y,pri,Q):
    _,g=np.unique(((t-H)//86400+3)//7,return_inverse=True)
    bs=np.stack([np.bincount(g,weights=~y),np.bincount(g,weights=y)],axis=1)
    w=np.where(y,.5/y.sum(),.5/(~y).sum())
    base=(Q[0]>pri)==y
    out={};stat=[]
    for name,q in zip(("CUT","mask","positions","words","lag"),Q):
        hit=(q>pri)==y
        stat.append(np.stack([np.bincount(g,weights=hit&~y),np.bincount(g,weights=hit&y)],axis=1))
        out[name]=(float(w@hit),float(np.mean((q-y)**2)),int((hit&~base).sum()),int((base&~hit).sum()))
    sel=np.random.default_rng(20261212).integers(len(bs),size=(2000,len(bs)))
    count=bs[sel].sum(1)
    ok=(count>0).all(1)
    ba=(np.asarray(stat)[:,sel[ok],:].sum(2)/count[ok][None,:,:]).mean(-1)
    return dict(n=len(t),blocks=len(bs),scores=out,CI=[np.quantile(ba[3]-ba[i],[.025,.975]).tolist() for i in [0,1,2,4]])

if __name__=="__main__":
    assert minute(1,3,1,1,1)[10:]==[1,0,0,0] and minute(3,3,1,3,1)[10:]==[0,1,0,0]
    p=Path("exotic54/private_predictions.npz")
    assert sha256(p.read_bytes()).hexdigest()=="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
    ref=np.load(p,allow_pickle=False)
    t,y,pri,q=[ref[k] for k in ("t","y","prior","cut")]
    assert len(t)==43800 and max(t)<END and np.all(t%H==0)
    data={}; total={}
    for yr in range(2017,2022):
        g=source(yr)
        o=t-H
        idx=np.flatnonzero((o>=hm(yr,11))&(o<hm(yr,12)))
        pool=[]
        for i in idx:
            s=featurize(g,o[i])
            if s is not None:pool.append((i,s))
        total[yr]=[len(idx),len(pool)]
        i,s=pool[40]
        cut=o[i]-60
        z=featurize({k:v for k,v in g.items() if k<=cut},o[i])
        assert all(np.array_equal(a,b) for a,b in zip(s,z))
        data[yr]=pool
    out={}; joined_i=[];joined_q=[]; alt_q=[]
    for yr in range(2019,2022):
        learn=[k for yy in range(2017,yr) for k in data[yy]]
        tt=np.array([i for i,s in learn]); va=np.array([i for i,s in data[yr]])
        assert max(t[tt])+H<min(t[va]-H)
        Q=[q[va]]
        for k in range(4):
            X=np.asarray([s[k] for i,s in learn]); Z=np.asarray([s[k] for i,s in data[yr]])
            sc=StandardScaler().fit(X)
            lr=LogisticRegression(C=.1,max_iter=300,tol=1e-10).fit(sc.transform(X),y[tt])
            Q.append(expit(logit(q[va])+np.clip(lr.decision_function(sc.transform(Z))-lr.intercept_[0],-1,1)*.25))
        recent=[pair for yy in range(2018,yr) for pair in data[yy]]
        tt2=np.array([i for i,s in recent])
        assert max(t[tt2])+H<min(t[va]-H)
        A=[q[va]]
        for k in range(4):
            X=np.asarray([s[k] for i,s in recent]); Z=np.asarray([s[k] for i,s in data[yr]])
            sc=StandardScaler().fit(X)
            lr=LogisticRegression(C=.1,max_iter=300,tol=1e-10).fit(sc.transform(X),y[tt2])
            A.append(expit(logit(q[va])+np.clip(lr.decision_function(sc.transform(Z))-lr.intercept_[0],-1,1)*.25))
        out[yr]=dict(with2017=score(t[va],y[va],pri[va],Q),without2017=score(t[va],y[va],pri[va],A))
        alt_q.append(A)
        joined_i.extend(va);joined_q.append(Q)
    jj=np.array(joined_i)
    u=np.concatenate(joined_q,axis=1);v=np.concatenate(alt_q,axis=1)
    Q0=[u[0],u[3],u[3],v[3],u[3]]
    print(json.dumps(dict(support=total,annual=out,with2017=score(t[jj],y[jj],pri[jj],u),
                          without2017=score(t[jj],y[jj],pri[jj],v),paired=score(t[jj],y[jj],pri[jj],Q0)['CI'][1])))
