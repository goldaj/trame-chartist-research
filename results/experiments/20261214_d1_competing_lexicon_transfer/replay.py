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
def parse(q,dynamic):
    win=1;delta=0;last=0;n=0;cost=0
    for i,s in enumerate(np.where(q[1:]==q[:-1],1,-1),1):
        cost+=1 if win==s else 3
        delta+=int(s)
        if (dynamic and abs(delta)>=2) or (not dynamic and i%4==0):
            if delta:win=(1 if delta>0 else -1)
            delta=0;last=i;n+=1
    return [win,len(q)-1-last,n],cost
assert parse(np.array([1,1,1,-1]),True)==([1,1,1],5)
def token(origin):
    p=[price(j) for j in range(origin-25*3600,origin,3600)]
    if None in p:return None
    d=np.diff(p);s=np.sign(d).astype(int)
    if (s==0).any():return None
    base=[d.sum(),abs(d).mean(),d.std(),(s>0).mean(),(s[1:]==s[:-1]).mean(),s[-1]]
    fx,cf=parse(s,False);dy,cd=parse(s,True)
    return np.r_[base,fx,dy],np.array([cf,cd]),fx[-1],dy[-1]
def actual(o,t):
    a0,z=price(o),price(t)
    return z>a0 if a0 is not None and z is not None else None
train=[];L=[]
for o in range(1388534400,cap-2*86400,86400):
    x=token(o);l=actual(o,o+86400)
    if x is not None and l is not None:train.append(x[0]);L.append(l)
r=np.load(ref);tt=r['t'];assert (tt>=cap).all() and (tt<end).all() and np.all(tt%86400==0)
Y=r['y'].astype(bool);Q=r['additive']>r['prior']
test=[];ix=[];check=0; costs=np.zeros(2,dtype=int);cuts=costs.copy();wins=costs.copy()
for j,t in enumerate(tt):
    o=int(t)-86400;x=token(o);q=actual(o,t)
    if q is not None:assert q==Y[j];check+=1
    if x is not None:
       z,d,a,b=x;test.append(z);ix.append(j);costs+=d;cuts +=[a,b];wins+=[d[0]<d[1],d[1]<d[0]]
ix=np.array(ix);y=Y[ix];q=Q[ix];X=np.asarray(train);T=np.asarray(test)
def ba(p,b):return sum(float(np.mean(p[b==i]==i)) for i in (0,1))/2
out=dict(n=len(y),n_train=len(L),label_check=check,ref=ba(q,y),global_ref=ba(Q,Y),ntrans=23*len(y),costs=costs.tolist(),cuts=cuts.tolist(),wins=wins.tolist(),pins=pins,arms={})
for name,cols in [('simple',range(6)),('fixed',range(9)),('adaptive',list(range(6))+list(range(9,12)))]:
    xx=X[:,cols];tt0=T[:,cols]
    sc=StandardScaler().fit(xx);M=LogisticRegression(C=1,max_iter=500,tol=1e-8).fit(sc.transform(xx),L)
    pp=M.predict_proba(sc.transform(tt0))[:,1];p=pp>.5;F=Q.copy();F[ix]=p
    out['arms'][name]=dict(ba=ba(p,y),glob=ba(F,Y),brier=float(((pp-y)**2).mean()),repair=int((~(q==y)&(p==y)).sum()),harm=int(((q==y)&~(p==y)).sum()))
print(json.dumps(out))
