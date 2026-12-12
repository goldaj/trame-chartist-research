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
    for end in (o-60,o-60-12*H):
        for w in (60,360):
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
    assert minute(1,3,1,1,1)[10:]==[1,0,0,0]
    p=Path("daily39/private_predictions.npz")
    assert sha256(p.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
    r=np.load(p,allow_pickle=False)
    t,y,pri,q=[r[k] for k in ("t","y","prior","additive")]
    assert len(t)==1826 and list(np.bincount(y.astype(int)))==[843,983] and t.max()<END
    D0=86400
    o=t-D0
    assert np.all(t%D0==0)
    data={}; total={}
    for yr in range(2017,2022):
        g=source(yr)
        idx=np.flatnonzero((o>hm(yr,11))&(o<=hm(yr,12)))
        pool=[]
        for i in idx:
            s=featurize(g,o[i])
            if s is not None:pool.append((i,s))
        total[yr]=[len(idx),len(pool)]
        i,s=pool[10];cut=o[i]-60
        z=featurize({k:v for k,v in g.items() if k<=cut},o[i])
        assert all(np.array_equal(a,b) for a,b in zip(s,z))
        data[yr]=pool
    def msg(y,pri,Q):
        w=np.where(y,.5/y.sum(),.5/(~y).sum())
        base=(Q[0]>pri)==y
        return {name:[float(w@(hit:=(v>pri)==y)),float(np.mean((v-y)**2)),
                 int((hit&~base).sum()),int((base&~hit).sum())]
                 for name,v in zip(("TWIN","mask","positions","words","lag"),Q)}
    out={}; late=[]; allq=[]
    for yr in range(2019,2022):
        learn=[k for yy in range(2017,yr) for k in data[yy]]
        tt=np.array([i for i,s in learn]); va=np.array([i for i,s in data[yr]])
        if len(tt)<50:continue
        assert max(t[tt])+20*D0<min(o[va])
        Q=[q[va]]
        for k in range(4):
            X=np.asarray([s[k] for i,s in learn]); Z=np.asarray([s[k] for i,s in data[yr]])
            sc=StandardScaler().fit(X)
            lr=LogisticRegression(C=.1,max_iter=300,tol=1e-10).fit(sc.transform(X),y[tt])
            Q.append(expit(logit(q[va])+np.clip(lr.decision_function(sc.transform(Z))-lr.intercept_[0],-1,1)*.25))
        out[yr]=dict(train=len(tt),n=len(va),BA=msg(y[va],pri[va],Q))
        late.extend(va);allq.append(Q)
    i=np.array(late)
    QQ=np.concatenate(allq,axis=1)
    whole=np.repeat(q[None,:],len(QQ),axis=0);whole[:,i]=QQ
    w=np.where(y,.5/y.sum(),.5/(~y).sum())
    oracle=((q>pri)==y);num=int((~oracle[i]).sum());oracle[i]=True
    print(json.dumps(dict(support=total,annual=out,n=len(i),oracle=float(w@oracle),repairable=num,
                          matched=msg(y[i],pri[i],QQ),fallback=msg(y,pri,whole))))
