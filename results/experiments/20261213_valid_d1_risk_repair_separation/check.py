import json,csv
from datetime import datetime,date,timedelta,time,timezone
from zoneinfo import ZoneInfo
from decimal import Decimal
from hashlib import sha256
from pathlib import Path
import xml.etree.ElementTree as ET
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from scipy.special import expit,logit
D=86400
Z=timezone.utc
L=ZoneInfo("America/New_York")
E=[["2017-01","2017-02-13",3],["2017-02","2017-03-13",3],["2017-03","2017-04-10",2.7],["2017-04","2017-05-08",2.8],["2017-05","2017-06-12",2.6],["2017-06","2017-07-10",2.5],["2017-07","2017-08-14",2.5],["2017-08","2017-09-11",2.5],["2017-09","2017-10-10",2.5],["2017-10","2017-11-13",2.6],["2017-11","2017-12-11",2.6],["2017-12","2018-01-16",2.8],["2018-01","2018-02-12",2.7],["2018-02","2018-03-12",2.8],["2018-03","2018-04-09",2.8],["2018-04","2018-05-14",3],["2018-05","2018-06-11",3],["2018-06","2018-07-09",3],["2018-07","2018-08-13",3],["2018-08","2018-09-10",3],["2018-09","2018-10-09",3],["2018-10","2018-11-13",3],["2018-11","2018-12-10",3],["2018-12","2019-01-14",3],["2019-01","2019-02-11",3],["2019-02","2019-03-11",2.8],["2019-03","2019-04-08",2.8],["2019-04","2019-05-13",2.6],["2019-05","2019-06-10",2.5],["2019-06","2019-07-08",2.7],["2019-07","2019-08-12",2.6],["2019-08","2019-09-09",2.4],["2019-09","2019-10-15",2.5],["2019-10","2019-11-05",2.3],["2019-11","2019-12-09",2.4],["2019-12","2020-01-13",2.5],["2020-01","2020-02-10",2.5],["2020-02","2020-03-09",2.5],["2020-03","2020-04-06",2.5],["2020-04","2020-05-11",2.6],["2020-05","2020-06-08",3],["2020-06","2020-07-13",2.7],["2020-07","2020-08-10",2.9],["2020-08","2020-09-14",3],["2020-09","2020-10-13",3],["2020-10","2020-11-09",2.8],["2020-11","2020-12-14",3],["2020-12","2021-01-11",3],["2021-01","2021-02-08",3],["2021-02","2021-03-08",3.1],["2021-03","2021-04-12",3.2],["2021-04","2021-05-10",3.4],["2021-05","2021-06-14",4],["2021-06","2021-07-12",4.8],["2021-07","2021-08-09",4.8],["2021-08","2021-09-13",5.2],["2021-09","2021-10-12",5.3],["2021-10","2021-11-08",5.7],["2021-11","2021-12-13",6]]
PINS=[
 ("../tmp-world-nominal-alias/2010-2019.csv","a9278f347b48b819d68f91961e3e1a18431514ae3763ef888cc9f1bdb064b254"),
 ("../tmp-world-nominal-alias/2020.csv","edcf1c8be9622f3cd92eb7de1847aefc3977e2118e2ff9af67f46614a5c306a7"),
 ("../tmp-world-nominal-alias/2021.csv","1be57e49c63a99f6002431a1030c8fbe539b71066c3eaf14f9f58ddc34492cea"),
 ("../tmp-world-spf-tips-bridge/real.csv","9014b3a8fcdca314c9555d95a28d6056f67dfabad866f7d31f0650e8228d413c"),
 ("../rate-treasury-pre2022/2021.xml","ced2a83af9ec7767e341628f857c45d30797662460b9ff614afe911c35451004")]
def day(d):return int(datetime.combine(date.fromisoformat(d),time(0),Z).timestamp())
def avail(d,h,tz):return int(datetime.combine(date.fromisoformat(d)+timedelta(days=1),time(h),tz).timestamp())
def get(p):
    q,s=p
    raw=Path(q).read_bytes()
    assert sha256(raw).hexdigest()==s
    return raw
def rates(p,col):
    out={}
    for x in csv.DictReader(get(p).decode("utf-8-sig").splitlines()):
        f=x["Date"]; d=datetime.strptime(f,"%m/%d/%y" if len(f.split("/")[-1])==2 else "%m/%d/%Y").date()
        if date(2017,1,1)<=d<date(2021,12,6) and x[col] not in ("","N/A"):
            assert d not in out
            out[d]=float(Decimal(x[col]))
    return out
def market():
    n={}
    for p in PINS[:3]:
        x=rates(p,"1 Yr")
        assert not n.keys()&x.keys()
        n.update(x)
    r=rates(PINS[3],"10 YR")
    for e in ET.fromstring(get(PINS[4])).iter():
        if e.tag.rsplit("}",1)[-1]!="properties":continue
        row={x.tag.rsplit("}",1)[-1]:x.text for x in e}
        d=date.fromisoformat(row["NEW_DATE"][:10])
        if d<date(2021,12,6) and row.get("TC_10YEAR"):
            assert d not in r and d.year==2021
            r[d]=float(Decimal(row["TC_10YEAR"]))
    ds=sorted(n.keys()&r.keys())
    return np.array([avail(d.isoformat(),6,Z) for d in ds]),np.array([[n[d],r[d]] for d in ds])
def survey():
    e=np.array([avail(d,0,L) for m,d,v in E]);v=np.array([v for m,d,v in E])
    assert [m for m,d,v in E]==[str(m) for m in np.arange(np.datetime64("2017-01"),np.datetime64("2021-12"),dtype="datetime64[M]")]
    starts=np.maximum.accumulate(np.where(np.r_[True,v[:-1]!=v[1:]],np.arange(len(v)),0))
    assert len(set(starts))==36 and len(v)==59 and (np.diff(e)>0).all()
    return e,v,starts
def select(o,A,M,e,v,s):
    i=np.searchsorted(A,o,side="right")-1;j=np.searchsorted(e,o,side="right")-1
    k=(i>=0)&(j>=1)&(o-A[i]<4*D)
    i,j=i[k],j[k]
    assert (o[k]>=A[i]).all() and (o[k]>=e[j]).all() and (e[j]>=e[s[j]]).all()
    N,R=M[i].T; ages=np.c_[(o[k]-e[j])/D,(o[k]-e[s[j]])/D,(o[k]-A[i])/D]
    return k,j,[N[:,None],np.c_[N,ages],np.c_[N-v[j],ages],np.c_[N-v[j-1],ages],np.c_[R,ages]]
def metric(y,p,q):
    hits=(p>q)==y
    return float((hits[y].mean()+hits[~y].mean())/2),float(np.mean((p-y)**2))
def pool():
    A,M=market();e,v,s=survey()
    assert datetime.fromtimestamp(avail("2018-03-12",0,L),Z).hour==4
    assert datetime.fromtimestamp(avail("2018-12-10",0,L),Z).hour==5
    p=Path("daily39/private_predictions.npz")
    assert sha256(p.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
    with np.load(p,allow_pickle=False) as f:t,y,pri,q=[f[w] for w in ("t","y","prior","additive")]
    assert len(t)==1826 and (t%86400==0).all() and t.max()<day("2022-01-01")
    start=day("2020-01-01");end=day("2021-12-06")
    o=t-D
    tr=t<start-20*D;te=(o>=start)&(o<end)
    kr,ir,X=select(o[tr],A,M,e,v,s)
    kv,iv,U=select(o[te],A,M,e,v,s)
    sample=day("2020-07-01")
    z,ind,F=select(np.array([sample]),A,M,e,v,s)
    cutA=A<=sample;cutC=e<=sample
    zz,indd,F2=select(np.array([sample]),A[cutA],M[cutA],e[cutC],v[cutC],s[cutC])
    assert z.all() and np.array_equal(ind,indd) and all(np.array_equal(a,b) for a,b in zip(F,F2))
    ytr=y[tr][kr]; yy=y[te][kv]; prior=pri[te][kv]; base=q[te][kv]
    obs=o[te][kv]
    Q=[base]
    for x,u in zip(X,U):
        sc=StandardScaler().fit(x)
        lr=LogisticRegression(C=.1,max_iter=300,tol=1e-10).fit(sc.transform(x),ytr)
        Q.append(expit(logit(base)+.25*np.clip(lr.decision_function(sc.transform(u))-lr.intercept_[0],-1,1)))
    p0=Path("../tmp-d1-preq-router/private.npz")
    assert sha256(p0.read_bytes()).hexdigest()=="7b2d8d8bf1d4c45fe78a20b2fc875bd4caf32e1a583f47c9aef257f0e1270155"
    with np.load(p0,allow_pickle=False) as f:
        assert all(np.array_equal(f[k],v) for k,v in [("t",t),("y",y),("pri",pri),("base",q)])
        chart=f["candidates"]
    hit=(q>pri)==y
    w=np.where(y,.5/sum(y),.5/sum(~y)); score=lambda h:float(w@h)
    j=np.flatnonzero(te)[kv]
    F=(chart>pri)!=(q>pri); cover=F.any(0)
    assert len(j)==705 and np.array_equal(q[j],base) and sum(cover&~hit)==69
    assert abs(metric(yy,Q[3],prior)[0]-.516790650835675)<1e-12
    assert abs(metric(yy,Q[5],prior)[0]-.5585703380057498)<1e-12
    armed=cover.copy()
    for k in (3,5):armed[j]|=(Q[k]>prior)!=(base>prior)
    assert sum(armed&~hit)==168 and sum(armed&hit)==226
    return t,y,pri,q,armed

import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
from sklearn.preprocessing import StandardScaler
from research.s3r_d1.compass_d1 import daily,cohort,DAY,END
from research.s3r_d1.twin import encode
from research.s3r_exotic.orbit import ridge
from research.token_grammar.wickchoir import read
H=3600
def features(t,p,lo,hi,i):
    a=abs(np.diff(np.log(p[:,-1])))
    def window(k):
        x=a[i[:,None]-np.arange(k,0,-1)]
        return np.c_[np.median(x,axis=1),x.max(axis=1)]
    ang=((t[i]//DAY+3)%7)*2*np.pi/7
    return [np.c_[window(7),window(20),np.log(hi[i].max(axis=1)/lo[i].min(axis=1))],
            a[i-1,None],np.c_[np.sin(ang),np.cos(ang)]]
def risk():
    end,x=read("H1",Path("input"),H)
    k=np.searchsorted(end,END);end,x=end[:k],x[:k]
    assert sha256(end.astype("<i8").tobytes()+x.astype("<f8").tobytes()).hexdigest()=="bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3"
    ds=[daily(end-H,x[:,j]) for j in (3,2,1,4)]
    t,p=ds[0];L,U,v=[y[1] for y in ds[1:]]
    for s,_ in ds[1:]:np.testing.assert_array_equal(t,s)
    assert np.all(L<=p) and np.all(p<=U)
    i=cohort(t);target=t[i+1]; y=p[i+1,-1]>p[i,-1]
    big=np.abs(np.log(p[i+1,-1]/p[i,-1]))>=.01
    F=features(t,p,L,U,i)
    stop=i[400]+1
    for a,b in zip(F,features(t[:stop],p[:stop],L[:stop],U[:stop],i[:401])):
        np.testing.assert_array_equal(a[:401],b)
    base=encode(t,p,i,v)["additive"]
    ix=[]; P=[[],[],[]]; S=[[],[],[]]; B=[]; prior=[]
    for yr in range(2017,2022):
        s=int(np.datetime64(str(yr),"s").astype(int));e=int(np.datetime64(str(yr+1),"s").astype(int))
        tr=target<s-20*DAY;te=(target>=s)&(target<e)
        ix.extend(np.flatnonzero(te));prior.extend([y[tr].mean()]*te.sum())
        B.extend(ridge(base[tr],base[te],y[tr]))
        for f,p,sel in zip(F,P,S):
            g=StandardScaler().fit(f[tr])
            lr=LogisticRegression(C=.1,max_iter=400,tol=1e-10).fit(g.transform(f[tr]),big[tr])
            ch=np.quantile(lr.predict_proba(g.transform(f[tr]))[:,1],.8)
            q=lr.predict_proba(g.transform(f[te]))[:,1]
            p.extend(q);sel.extend(q>=ch)
    y,t,big=y[ix],target[ix],big[ix]
    assert len(y)==1826 and t.max()<END
    p=Path("daily39/private_predictions.npz")
    assert sha256(p.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
    with np.load(p,allow_pickle=False) as g:
        for name,val in [("t",t),("y",y),("prior",prior)]:np.testing.assert_array_equal(g[name],val)
        np.testing.assert_allclose(g["additive"],B,rtol=0,atol=1e-12)
        np.testing.assert_array_equal(g["additive"]>g["prior"],np.asarray(B)>prior)
    hit=(np.array(B)>prior)==y
    w=np.where(y,.5/sum(y),.5/sum(~y)); bal=w*(hit-.5)
    def block(g):
        return dict(n=int(sum(g)),move_rate=float(np.mean(big[g])),recall=float(sum(big&g)/sum(big)),
                    weight=float(sum(w[g])), edge=float(sum(bal[g])))
    R=[]
    for q,g in zip(np.array(P),np.array(S)):
        R.append(dict(auc=roc_auc_score(big,q),brier=float(np.mean((q-big)**2)),**block(g)))
    return t,y,np.array(prior),np.array(B),np.array(P),np.array(S),R

def main():
    t,y,pr,q,mask=pool()
    t2,y2,pr2,q2,P,S,orig=risk()
    for v,z in zip((t,y,pr),(t2,y2,pr2)): np.testing.assert_array_equal(v,z)
    np.testing.assert_allclose(q,q2,rtol=0,atol=1e-12)
    d=q>pr
    np.testing.assert_array_equal(d,q2>pr2)
    assert abs(orig[0]["auc"]-.6473454836377928)<1e-12 and sum(S[0])==406
    repair=(d!=y)&mask;harm=(d==y)&mask
    mo=(t.astype("datetime64[s]")-np.timedelta64(1,"D")).astype("datetime64[M]")
    cells=[]
    for a in np.unique(mo):
        for z in (False,True):
            g=(mo==a)&(d==z)
            r=np.flatnonzero(repair&g);h=np.flatnonzero(harm&g)
            if len(r) and len(h):cells.append((r,h))
    R=[]
    w=np.where(y,.5/sum(y),.5/sum(~y))
    for p,s in zip(P,S):
        a,b=0,0
        for r,h in cells:
            dz=p[r,None]-p[h]
            a+=np.sum(dz>0)+.5*np.sum(dz==0);b+=dz.size
        R.append(dict(auc=roc_auc_score(repair[mask],p[mask]),conditional=float(a/b),pairs=b,
          n=int(sum(s&mask)),repairs=int(sum(s&repair)),harms=int(sum(s&harm)),
          weighted_repair=float(sum(w[s&repair])),weighted_harm=float(sum(w[s&harm]))))
    print(json.dumps(dict(metrics=R,repair=int(sum(repair)),harm=int(sum(harm)),strata=len(cells))))
if __name__=="__main__":main()
