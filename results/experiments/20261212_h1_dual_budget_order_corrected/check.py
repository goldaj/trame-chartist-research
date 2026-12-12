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

ALPH=(-1,0,1)
def parse(seq,mode):
    j=0; buf=[]; num=0; abc=set(); out=[]; T,M=(4,3)
    for i,x in enumerate(seq,1):
        assert x in ALPH
        buf.append(x)
        if x:num+=1;abc.add(x)
        hit_t=i-j>=T
        hit_m=mode=="dual" and num>=M
        if not (hit_t or hit_m):continue
        reason="both" if hit_t and hit_m else "time" if hit_t else "motion"
        out.append((j,i,tuple(buf),reason,T,M))
        T,M=(6,2) if len(abc)==1 and mode!="fixed" else (4,3)
        j=i;buf=[];num=0;abc=set()
    return tuple(out),(j,tuple(buf),T-len(buf),M-num)


def featurize(g,o):
    keys=list(range(int(o)-3660,int(o),60))
    if not all(k in g for k in keys):return None
    r=1e4*np.diff(np.log([float(g[k][3]) for k in keys]))
    a=tuple(int(x) for x in np.where(abs(r)>1,np.sign(r),0))
    q,fr=parse(a,"dual")
    z=q[-4:];assert len(z)==4
    main=[(y-x)/6 for x,y,*_ in z]+[r[x:y].sum()/30 for x,y,*_ in z]+[sum(v)/6 for x,y,v,*_ in z]+[len(fr[1])/6,r[fr[0]:].sum()/30]
    lab=np.array([[(reason==k) for k in ("both","time","motion")] for _,_,_,reason,_,_ in z],float)
    order=sorted(range(4),key=lambda j:sha256(f"20261212:{int(o)}:{j}".encode()).digest())
    alt=lab[order]
    assert np.array_equal(lab.sum(0),alt.sum(0))
    return [np.r_[main],np.r_[main,lab.ravel()],np.r_[main,alt.ravel()],np.r_[main,lab.mean(0)]]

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
    for name,q in zip(("CUT","no_reason","real_reason","causal_scramble","histogram"),Q):
        hit=(q>pri)==y
        stat.append(np.stack([np.bincount(g,weights=hit&~y),np.bincount(g,weights=hit&y)],axis=1))
        out[name]=(float(w@hit),float(np.mean((q-y)**2)),int((hit&~base).sum()),int((base&~hit).sum()))
    sel=np.random.default_rng(20261212).integers(len(bs),size=(2000,len(bs)))
    count=bs[sel].sum(1)
    ok=(count>0).all(1)
    ba=(np.asarray(stat)[:,sel[ok],:].sum(2)/count[ok][None,:,:]).mean(-1)
    return dict(n=len(t),blocks=len(bs),scores=out,CI=[np.quantile(ba[2]-ba[i],[.025,.975]).tolist() for i in [0,1,3,4]])

if __name__=="__main__":
    A=(-1,-1,0,-1,-1,-1,0,0);B=(-1,-1,0,0,-1,-1,-1,0)
    a,_=parse(A,"dual");b,_=parse(B,"dual")
    assert [z[1] for z in a]==[z[1] for z in b] and [z[3] for z in a]!=[z[3] for z in b]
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
    out={}; joined_i=[];joined_q=[]; reason_varies=0
    for yr in range(2018,2022):
        learn=[k for yy in range(2017,yr) for k in data[yy]]
        tt=np.array([i for i,s in learn]); va=np.array([i for i,s in data[yr]])
        assert max(t[tt])+H<min(t[va]-H)
        Q=[q[va]]
        reason_varies+=sum(not np.array_equal(s[1],s[2]) for _,s in data[yr])
        for k in range(4):
            X=np.asarray([s[k] for i,s in learn]); Z=np.asarray([s[k] for i,s in data[yr]])
            sc=StandardScaler().fit(X)
            lr=LogisticRegression(C=.1,max_iter=300,tol=1e-10).fit(sc.transform(X),y[tt])
            Q.append(expit(logit(q[va])+np.clip(lr.decision_function(sc.transform(Z))-lr.intercept_[0],-1,1)*.25))
        out[yr]=score(t[va],y[va],pri[va],Q)
        joined_i.extend(va);joined_q.append(Q)
    jj=np.array(joined_i)
    assert len(jj)==2855 and reason_varies>0
    assert len({tuple(sorted(range(4),key=lambda j:sha256(f"20261212:{int(o[i])}:{j}".encode()).digest())) for i in jj})>1
    assert abs(score(t[jj],y[jj],pri[jj],np.concatenate(joined_q,axis=1))["scores"]["real_reason"][0]-.55025479)<1e-8
    print(json.dumps(dict(support=total,annual=out,reason_permutation_changes=reason_varies,joint=score(t[jj],y[jj],pri[jj],np.concatenate(joined_q,axis=1)))))
