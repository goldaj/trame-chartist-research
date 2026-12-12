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
    return o,h,l,c,v

def side(x,l,h):return -1 if x<=l else 1 if x>=h else 0
def parser(bars,anchor):
    n=len(bars);lo=anchor*D('0.9995');hi=anchor*D('1.0005')
    first=last=firstguess=lastguess=0
    ambiguous=False; last_uncertain_at=None
    nL=nH=n2=last_i=npos=0;last_i=-1
    for i,(o,h,l,c,v) in enumerate(bars):
        if not v:continue
        npos+=1
        L=l<=lo;H=h>=hi
        nL+=L;nH+=H;n2+=L and H
        if not (L or H):continue
        both=L and H
        f=side(o,lo,hi) if both else (1 if H else -1)
        z=side(c,lo,hi) if both else f
        ambiguous|=both and (not f or not z)
        if not z:last_uncertain_at=i
        fguess=f or (-1 if c>=o else 1);zguess=z or -fguess
        if last_i<0:first=f;firstguess=fguess
        last=z;lastguess=zguess;last_i=i
    a=[nL/n,nH/n,n2/n,(n-1-last_i)/n,npos/n]
    t=lambda f,z:[f,z,int(bool(f)),int(bool(z))]
    return a,t(first,last),t(0,0) if ambiguous else t(first,last),t(firstguess,lastguess),last_uncertain_at is not None and last_i>last_uncertain_at and bool(last)

def featurize(g,o):
    alias=[int(o)-60-60*k-d for d in (0,12*H) for k in range(360)]
    if not all(k in g for k in alias):return None
    xs=[]
    for w in (60,360):
        end=int(o)-60
        keys=list(range(end-60*(w-1),end+1,60))
        assert max(keys)<=o-60
        if keys[0]-60 not in g:return None
        xs.append(parser([g[k] for k in keys],g[keys[0]-60][3]))
    a=np.concatenate([x[0] for x in xs])
    return np.array([a]+[np.r_[a,xs[0][j],xs[1][j]] for j in (1,2,3)]+
                     [np.array([xs[0][4],xs[1][4]])],dtype=object)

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
    for name,q in zip(("CUT","touches","certain","sticky","body"),Q):
        hit=(q>pri)==y
        stat.append(np.stack([np.bincount(g,weights=hit&~y),np.bincount(g,weights=hit&y)],axis=1))
        out[name]=(float(w@hit),float(np.mean((q-y)**2)),int((hit&~base).sum()),int((base&~hit).sum()))
    sel=np.random.default_rng(20261212).integers(len(bs),size=(2000,len(bs)))
    count=bs[sel].sum(1)
    ok=(count>0).all(1)
    ba=(np.asarray(stat)[:,sel[ok],:].sum(2)/count[ok][None,:,:]).mean(-1)
    return dict(n=len(t),blocks=len(bs),scores=out,CI=[np.quantile(ba[2]-ba[i],[.025,.975]).tolist() for i in [0,1,3,4]])

if __name__=="__main__":
    assert parser([(D(100),D(101),D(99),D(100),1),(D(100),D(101),D(100),D(101),1)],D(100))[1]==[0,1,0,1]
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
                 for name,v in zip(("TWIN","touches","certain","sticky","body"),Q)}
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
    hits=(QQ>pri[i])==y[i]
    base=hits[0]
    masks=hits[1:]&~base[None,:]
    ul=np.any(masks,axis=0)
    wi=np.where(y[i],.5/y[i].sum(),.5/(~y[i]).sum())
    names=("TWIN","touches","certain","sticky","body")
    picked=[]
    for yr in range(2019,2022):
        aset=(o[i]>hm(yr,11))&(o[i]<=hm(yr,12))
        a=np.argmax(hits[:,aset]@wi[aset]);picked.append((yr,names[a],float(hits[a,aset]@wi[aset])))
    assert len(i)==89 and bool((masks.sum(0)<=4).all())
    print(json.dumps(dict(n=len(i),classes=np.bincount(y[i].astype(int)).tolist(),
        repaired=[int(x.sum()) for x in masks],exclusive=[int((x&(masks.sum(0)==1)).sum()) for x in masks],
        recoverable=int(ul.sum()),totalerrors=int((~base).sum()),
        local=float(wi@base),local_oracle=float(wi@(base|ul)),annual_oracle=sum(x[2] for x in picked),picks=picked,
        whole=float(w@((q>pri)==y)),whole_oracle=float(w@((q>pri)==y)+w[i]@ul),support_oracle=float(w@oracle))))
