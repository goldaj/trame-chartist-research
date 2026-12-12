import json,csv
import xml.etree.ElementTree as ET
from collections import Counter
from datetime import datetime,date,timedelta
from decimal import Decimal
from hashlib import sha256
from pathlib import Path
from statistics import median

def read(p,pin):
    raw=(Path('..') / p).read_bytes()
    assert sha256(raw).hexdigest()==pin
    return raw

def bp(x):
    y=Decimal(x)*100
    assert y==int(y)
    return int(y)

def s(x):return int(x>0)-int(x<0)

import numpy as np
from datetime import time,timezone
from zoneinfo import ZoneInfo
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from scipy.special import expit,logit
D0=86400
Z=timezone.utc

def csv_rate(path,pin,column):
    out={}
    for x in csv.DictReader(read(path,pin).decode("utf-8-sig").splitlines()):
        f=x["Date"]
        d=datetime.strptime(f,"%m/%d/%y" if len(f.split("/")[-1])==2 else "%m/%d/%Y").date()
        if date(2015,1,1)<=d<date(2021,12,6) and x[column] not in ("","N/A"):
            assert d not in out
            out[d]=bp(x[column])
    return out

def market():
    n={}
    for f,pin in [('2010-2019','a9278f347b48b819d68f91961e3e1a18431514ae3763ef888cc9f1bdb064b254'),
                  ('2020','edcf1c8be9622f3cd92eb7de1847aefc3977e2118e2ff9af67f46614a5c306a7'),
                  ('2021','1be57e49c63a99f6002431a1030c8fbe539b71066c3eaf14f9f58ddc34492cea')]:
        q=csv_rate(f'tmp-world-nominal-alias/{f}.csv',pin,'10 Yr')
        assert not n.keys()&q.keys()
        n.update(q)
    r=csv_rate("tmp-world-spf-tips-bridge/real.csv","9014b3a8fcdca314c9555d95a28d6056f67dfabad866f7d31f0650e8228d413c","10 YR")
    raw=read("rate-treasury-pre2022/2021.xml","ced2a83af9ec7767e341628f857c45d30797662460b9ff614afe911c35451004")
    for node in ET.fromstring(raw).iter():
        if node.tag.rsplit('}',1)[-1]!='properties':continue
        row={x.tag.rsplit('}',1)[-1]:x.text for x in node}
        d=date.fromisoformat(row['NEW_DATE'][:10])
        if d<date(2021,12,6) and row.get('TC_10YEAR'):
            assert d not in r and d.year==2021
            r[d]=bp(row['TC_10YEAR'])
    ds=sorted(n.keys()&r.keys())
    V=np.array([(n[d],n[d]-r[d],d.weekday()) for d in ds])
    A=np.array([int(datetime.combine(d+timedelta(days=1),time(6),Z).timestamp()) for d in ds])
    return A,V

def survey():
    e=[
("2015-02-13",210),("2015-05-15",214),("2015-08-14",215),("2015-11-13",215),
("2016-02-12",212),("2016-05-13",220),("2016-08-12",215),("2016-11-14",222),
("2017-02-10",230),("2017-05-12",230),("2017-08-11",225),("2017-11-13",220),
("2018-02-09",225),("2018-05-11",230),("2018-08-10",220),("2018-11-13",221),
("2019-03-22",220),("2019-05-10",220),("2019-08-09",220),("2019-11-15",220),
("2020-02-14",220),("2020-05-15",214),("2020-08-14",203),("2020-11-16",212),
("2021-02-12",220),("2021-05-14",230),("2021-08-13",244),("2021-11-15",255)]
    return np.array([int(datetime.combine(date.fromisoformat(d)+timedelta(days=1),time(),ZoneInfo('America/New_York')).timestamp()) for d,v in e]),np.array([v for d,v in e])

def feat(o,m,v,s,e):
    i=np.searchsorted(m,o,side='right')-1;j=np.searchsorted(s,o,side='right')-1
    k=np.maximum(i,0);b=np.maximum(j,0);p=np.maximum(j-1,0)
    ok=(i>=0)&(j>=1)&(o-m[k]<4*D0)&(o<1638748800)  # 2021-12-06 UTC
    assert np.all(m[k[ok]]<=o[ok]) and np.all(s[b[ok]]<=o[ok])
    C=np.c_[(o-m[k])/D0,(o-s[b])/D0,np.eye(7)[v[k,2]]]
    T=v[k,0]-v[k,1]
    M=np.c_[C,v[k,:2],T]
    def band(x):
        a=np.eye(5)[np.digitize(v[k,1]-x,[-50,-10,10,50])]
        return np.c_[M,a,a*(T>=0)[:,None]]
    return (band(200),M,band(e[b]),band(e[p])),ok,j

def summarize(t,y,pri,Q):
    def score(p):
        hit=(p>pri)==y
        return float((hit[y].mean()+hit[~y].mean())/2),float(np.mean((p-y)**2))
    names=["TWIN","fixed200","market","SPF","lagEdition"]
    res=dict(n=len(y),scores=dict(zip(names,[score(x) for x in Q])))
    base=(Q[0]>pri)==y;hit=(Q[3]>pri)==y
    res["changes"]=[int((hit&~base).sum()),int((base&~hit).sum())]
    _,g=np.unique((t-D0).astype("datetime64[s]").astype("datetime64[M]"),return_inverse=True)
    den=np.stack([np.bincount(g,weights=~y),np.bincount(g,weights=y)],axis=1)
    stat=[]
    for h in Q:
        z=(h>pri)==y
        stat.append(np.stack([np.bincount(g,weights=z&~y),np.bincount(g,weights=z&y)],axis=1))
    ix=np.random.default_rng(20261212).integers(len(den),size=(2000,len(den)))
    count=den[ix].sum(1); ok=(count>0).all(1)
    b=(np.asarray(stat)[:,ix[ok],:].sum(2)/count[ok][None,:,:]).mean(-1)
    res["CI"]=[np.quantile(b[3]-b[k],[.025,.975]).tolist() for k in [0,1,2,4]]
    return res

if __name__=="__main__":
    p=Path("daily39/private_predictions.npz")
    assert sha256(p.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
    r=np.load(p,allow_pickle=False)
    t,y,pri,q=[r[k] for k in ("t","y","prior","additive")]
    assert len(t)==1826 and list(np.bincount(y.astype(int)))==[843,983] and t.max()<1640995200 and np.all(t%D0==0)
    from research.token_grammar.wickchoir import read as btc_read
    from research.s3r_d1.compass_d1 import daily,cohort
    z,a=btc_read("H1",Path("input"),3600);cut=np.searchsorted(z,1640995200);z,a=z[:cut],a[:cut]
    assert sha256(z.astype("<i8").tobytes()+a.astype("<f8").tobytes()).hexdigest()=="bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3"
    dt,px=daily(z-3600,a[:,3]);ii=cohort(dt)
    tt=dt[ii+1]; yy=px[ii+1,-1]>px[ii,-1]
    tr=(tt<1483228800-20*D0)
    m,v=market();ss,e=survey()
    F,keep,k=feat(dt[ii][tr],m,v,ss,e)
    o=t-D0; M,ok,j=feat(o,m,v,ss,e)
    assert not np.any(tt[tr]>=t.min())
    cut=o[500]
    J,jj,_=feat(o[:501],m[m<=cut],v[m<=cut],ss[ss<=cut],e[ss<=cut])
    np.testing.assert_array_equal(jj,ok[:501])
    for u,b in zip(J,M):np.testing.assert_array_equal(u[jj],b[:501][jj])
    shifted=[int(np.count_nonzero(np.any(M[2][ok]!=M[i][ok],axis=1))) for i in [0,3]]
    assert min(shifted)>0
    Q=[q]
    for f,g in zip(F,M):
        sc=StandardScaler().fit(f[keep])
        lr=LogisticRegression(C=.1,max_iter=300,tol=1e-10).fit(sc.transform(f[keep]),yy[tr][keep])
        pred=q.copy()
        pred[ok]=expit(logit(q[ok])+np.clip(lr.decision_function(sc.transform(g[ok]))-lr.intercept_[0],-1,1)*.25)
        Q.append(pred)
    out={"band_changes_current_vs_fixed_and_lag":shifted,"train":int(keep.sum()),"train_editions":int(np.unique(k[keep]).size),"eval_editions":int(np.unique(j[ok]).size),
         "all":summarize(t,y,pri,Q),"matched":summarize(t[ok],y[ok],pri[ok],[x[ok] for x in Q])}
    print(json.dumps(out))
