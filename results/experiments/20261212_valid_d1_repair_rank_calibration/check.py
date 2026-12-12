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
def main():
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
    n=len(y); available=np.zeros(n,bool); available[j]=True
    ext=np.zeros((n,2),bool)
    ext[j]=np.stack([(Q[k]>prior)!=(base>prior) for k in (3,5)],axis=1)
    active=cover|ext.any(1)
    assert len(y)==1826 and (t<day("2022-01-01")).all()
    assert sum(active&~hit)==168 and sum(active&hit)==226
    direction=q>pri
    m=logit(q)-logit(pri)
    X=np.c_[direction,abs(m),F.sum(0),ext.sum(1),available]
    month=(o.astype("datetime64[s]").astype("datetime64[M]").astype("datetime64[s]").astype("int64"))
    def predict(k,V):
        prob=np.zeros(k); used=np.zeros(k,bool); fit=0
        for a in np.unique(month[:k]):
            te=(month[:k]==a)&active[:k]
            tr=active[:k]&(t[:k]<a-20*D)
            target=~hit[:k][tr]
            if not te.any() or min(sum(target),sum(~target))<30:continue
            assert max(t[:k][tr])<a-20*D
            scale=StandardScaler().fit(V[:k][tr])
            lr=LogisticRegression(C=.1,max_iter=300,tol=1e-10).fit(scale.transform(V[:k][tr]),target)
            prob[te]=lr.predict_proba(scale.transform(V[:k][te]))[:,1]
            used[te]=True;fit+=1
        return prob,used,fit
    from sklearn.metrics import roc_auc_score
    a,ua,_=predict(n,X[:,:2]); b,u,_=predict(n,X)
    assert np.array_equal(ua,u) and u.sum()==311
    assert abs(max(a)-.5768974409203076)<1e-10 and abs(max(b)-.6489361171874256)<1e-10
    c=np.zeros(n); groups=[]
    for mo in np.unique(month[u]):
        tr=active&(t<mo-20*D)
        assert min(sum((~hit)[tr]),sum(hit[tr]))>=30
        c[(month==mo)&u]=np.mean((~hit)[tr])
        for d in (False,True):
            g=np.flatnonzero((month==mo)&u&(direction==d))
            if len(g): groups.append(g)
    labels=~hit
    assert sum(map(len,groups))==u.sum()
    pairs={}
    for g in groups:
        yes=g[labels[g]];no=g[~labels[g]]
        if len(yes)*len(no):
            yr=int(o[g[0]].astype("datetime64[s]").astype("datetime64[Y]").astype(int))+1970
            pairs.setdefault(yr,[]).append((yes,no))
    def ac(p, seq):
        tot=k=0
        for ys,ns in seq:
            v=p[ys,None]-p[ns]
            k+=v.size;tot+=np.sum(v>0)+.5*np.sum(v==0)
        return float(tot/k),k
    pool=[pair for group in pairs.values() for pair in group]
    R={}
    for key,p in [("base_rate",c),("simple",a),("context",b)]:
        R[key]=dict(brier=float(np.mean((p[u]-labels[u])**2)),bias=float(np.mean(p[u]-labels[u])),
          auc=roc_auc_score(labels[u],p[u]),conditional=ac(p,pool),years={y:ac(p,g) for y,g in pairs.items()})
    rng=np.random.default_rng(20261212);pl=[]
    for _ in range(999):
        p=b.copy()
        for g in groups:p[g]=b[rng.permutation(g)]
        pl.append(ac(p,pool)[0])
    R["placebo"]=[float(np.median(pl)),float(np.mean(np.array(pl)>=R["context"]["conditional"][0]-1e-15))]
    print(json.dumps(dict(metrics=R,n=int(u.sum()),repairs=int(sum(u&labels)),strata=len(groups),mixed=sum(map(len,pairs.values())))))
if __name__=="__main__":main()
