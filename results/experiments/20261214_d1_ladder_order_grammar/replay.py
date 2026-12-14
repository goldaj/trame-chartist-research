"""Research only; minute files 2014–21 and frozen TWIN."""
import csv,gzip,hashlib,math,json,sys
from pathlib import Path
from datetime import datetime
import numpy as np
from sklearn.linear_model import LogisticRegression, HuberRegressor
from sklearn.preprocessing import StandardScaler

data,ref=map(Path,sys.argv[1:])
sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
pins={"2014":"73050e76f337b5dcb6f9580cc02be81847198a2e34a22e94128cbe42ffcbf6e0","2015":"e5b3cc33ea278777052e7ca405eb7d937571df40dd48fe9fd2ae46e69699b8c3","2016":"c8cd9b559355101b5c7d17d55e6334c9c243c022efadb692356f4fb2693d7335","2017":"4c215e549bc5898ef52f299332baf65753384ffa19bd0163ec3b8a3eb3927c5e","2018":"5d545a64fe6358f7fad25c60086f91753318c8cff5c213f6dee929efc8eec822","2019":"0398e6c1e3989710b5354a32f1da76c6db47cc965e6c0d34a40578f799665e8c","2020":"cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532","2021":"3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70"}
assert sha(ref)=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
end=1640995200; cap=1483228800
hours={};past=0
for yr,h in pins.items():
    f=data/f"BTCUSD_bitstamp_1min_{yr}.csv.gz";assert sha(f)==h
    lo=int(datetime.fromisoformat(yr+"-01-01T00:00:00+00:00").timestamp())
    hi=int(datetime.fromisoformat(str(int(yr)+1)+"-01-01T00:00:00+00:00").timestamp())
    with gzip.open(f,"rt") as fp:
       for row in csv.DictReader(fp):
          at=int(datetime.fromisoformat(row["datetime_utc"]).timestamp())
          assert past<at and lo<=at<hi and at%60==0
          past=at
          if at+60>=end: continue
          closing=(at//3600+1)*3600
          m,p,ok=hours.get(closing,(0,None,True))
          hours[closing]=(m+1,math.log(float(row["close"])) if (at+60)%3600==0 else p,ok and (at%3600)//60==m)
def price(t):
    m,p,g=hours.get(t,(0,None,False))
    return p if m==60 and g else None
def block(a):
    s=[]; depth=0; cancels=0
    for v in a:
       if s and v*s[-1]<0 and abs(v)>=abs(s[-1]):
           v+=s.pop(); cancels+=1
       if v!=0:s.append(v)
       depth=max(depth,len(s))
    return cancels/len(a),sum(np.sign(s))/len(a),depth/len(a),sum(s)/max(np.abs(a).sum(),1e-20)
assert block(np.array([1.,-1.]))==(0.5,0,0.5,0)
assert block(np.array([-2.,1.]))==(0,-0.0,1,-1/3)
def input_at(o):
    p=[price(j) for j in range(o-86400,o,3600)]
    if None in p:return None
    r=np.diff(p);nz=np.abs(r[r!=0])
    now=r/(np.median(nz) if len(nz) else 1)
    permutation=np.random.default_rng(o//86400+89631).permutation(len(r))
    basic=np.r_[now.sum(),(now>0).mean(),(now<0).mean(),np.quantile(now,[.1,.5,.9]),np.abs(now).mean()]
    return np.r_[basic,block(now),block(now[permutation])]
def actual(o,t):
    x,z=price(o),price(t)
    return z>x if x is not None and z is not None else None
X=[];L=[]
for o in range(1388534400,cap-2*86400,86400):
    x=input_at(o);l=actual(o,o+86400)
    if x is not None and l is not None:X.append(x);L.append(l)
X=np.asarray(X)
r=np.load(ref);tt=r['t'];assert (tt>=cap).all() and (tt<end).all() and np.all(tt%86400==0)
Y=r['y'].astype(bool);Q=r['additive']>r['prior']
U=[]; ix=[];check=0
for j,t in enumerate(tt):
    o=int(t)-86400;x=input_at(o);q=actual(o,t)
    if q is not None:assert q==Y[j];check+=1
    if x is not None:U.append(x);ix.append(j)
U=np.array(U);ix=np.array(ix);y=Y[ix];q=Q[ix]
def ba(p):return sum(float((p[y==i]==i).mean()) for i in (0,1))/2
out=dict(n=len(y),n_train=len(L),label_check=check,ref=ba(q),pins=pins,arms={})
for name,cols in (('simple',list(range(7))),('ordered',list(range(11))),('permuted',list(range(7))+list(range(11,15)))):
    sc=StandardScaler().fit(X[:,cols])
    model=LogisticRegression(C=1,max_iter=500,tol=1e-8).fit(sc.transform(X[:,cols]),L)
    pp=model.predict_proba(sc.transform(U[:,cols]))[:,1];p=pp>.5
    out['arms'][name]=dict(ba=ba(p),brier=float(((pp-y)**2).mean()),repair=int((~(q==y)&(p==y)).sum()),harm=int(((q==y)&~(p==y)).sum()))
print(json.dumps(out))
