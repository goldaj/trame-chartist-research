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
    alias=[int(o)-60-60*k-d for d in (0,H) for k in range(20)]
    if not all(k in g for k in alias):return None
    xs=[]
    for w in (5,20):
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
    for name,q in zip(("CUT","full","zero_restored","zero_placebo","matched_fit"),Q):
        hit=(q>pri)==y
        stat.append(np.stack([np.bincount(g,weights=hit&~y),np.bincount(g,weights=hit&y)],axis=1))
        out[name]=(float(w@hit),float(np.mean((q-y)**2)),int((hit&~base).sum()),int((base&~hit).sum()))
    sel=np.random.default_rng(20261212).integers(len(bs),size=(2000,len(bs)))
    count=bs[sel].sum(1)
    ok=(count>0).all(1)
    ba=(np.asarray(stat)[:,sel[ok],:].sum(2)/count[ok][None,:,:]).mean(-1)
    return dict(n=len(t),blocks=len(bs),scores=out,CI=[np.quantile(ba[1]-ba[i],[.025,.975]).tolist() for i in [0,2,3,4]])

if __name__=="__main__":
    synth=[(D(100),D(101),D(99),D('100.01'),1),(D('100.01'),D(101),D('100.01'),D(101),1)]
    f=parser(synth,D(100))
    assert f[1]==[0,1,0,1] and f[2]==[0,0,0,0] and f[4]
    assert parser(synth[:1],D(100))[1]==[0,0,0,0]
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
    out={}; joined_i=[];joined_q=[]
    for yr in range(2018,2022):
        learn=[k for yy in range(2017,yr) for k in data[yy]]
        tt=np.array([i for i,s in learn]); va=np.array([i for i,s in data[yr]])
        assert max(t[tt])+H<min(t[va]-H)
        Q=[q[va]]
        X=np.asarray([s[2] for i,s in learn])
        Z=np.asarray([s[2] for i,s in data[yr]])
        R=np.asarray([s[4] for i,s in learn]).astype(bool)
        S=np.asarray([s[4] for i,s in data[yr]]).astype(bool)
        sc=StandardScaler().fit(X)
        U=sc.transform(X); V=sc.transform(Z)
        lr=LogisticRegression(C=.1,max_iter=300,tol=1e-10).fit(U,y[tt])
        def pred(model,v):
            return expit(logit(q[va])+np.clip(model.decision_function(v)-model.intercept_[0],-1,1)*.25)
        E=V.copy(); W=U.copy(); P=V.copy(); counts=[]
        for j,c in enumerate((11,15)):
            assert np.all(Z[S[:,j],c]!=0) and np.all(X[R[:,j],c]!=0)
            E[S[:,j],c]=0
            W[R[:,j],c]=0
            ids=np.flatnonzero(~S[:,j]&(Z[:,c]!=0))
            ids=sorted(ids,key=lambda i:sha256(f"20261212:{t[va[i]]-H}".encode()).digest())[:sum(S[:,j])]
            P[ids,c]=0
            counts.append([int(sum(S[:,j])),len(ids)])
        m=LogisticRegression(C=.1,max_iter=300,tol=1e-10).fit(W,y[tt])
        Q.extend([pred(lr,V),pred(lr,E),pred(lr,P),pred(m,E)])
        assert np.array_equal(Q[1][~S.any(1)], Q[2][~S.any(1)])
        out[yr]=score(t[va],y[va],pri[va],Q)
        out[yr]["removed"]=counts
        restored=S.any(1)
        acts=[(x>pri[va])==y[va] for x in Q]
        out[yr]["attribution"]=[[int(np.sum((a&~acts[0])&m)),int(np.sum((~a&acts[0])&m))] for m in (restored,~restored) for a in acts[1:3]]
        joined_i.extend(va);joined_q.append(Q)
    jj=np.array(joined_i)
    assert len(jj)==2856 and abs(score(t[jj],y[jj],pri[jj],np.concatenate(joined_q,axis=1))["scores"]["full"][0]-.56161)<.00001
    print(json.dumps(dict(support=total,annual=out,restored=[int(sum(s[4][j] for yy in range(2018,2022) for _,s in data[yy])) for j in range(2)],joint=score(t[jj],y[jj],pri[jj],np.concatenate(joined_q,axis=1)))))
