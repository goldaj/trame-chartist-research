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
import itertools
from collections import Counter,defaultdict
W=list(itertools.product((-1,1),repeat=8))
def ex(w):
    s=0
    for i,x in enumerate(w,1):
       s+=x
       if abs(s)==2:return s//2,i
    return 0,0
LEX={}
for w in W:
    key=(sum(w),)+ex(w)
    best=min((sum(a!=b for a,b in zip(w,v))//2 for v in W if sum(v)==key[0] and ex(v)[0]!=key[1]),default=9)
    LEX[w]=(key,(best if best<9 else 0,int(best==9)))
assert LEX[(1,1,1,1,-1,-1,-1,-1)][1]==(2,0)
assert LEX[(1,1,1,-1,1,-1,-1,-1)][1]==(1,0)
def token(origin):
    p=[price(j) for j in range(origin-25*3600,origin,3600)]
    if None in p:return None
    d=np.sign(np.diff(p))
    if (d==0).any():return None
    return [LEX[tuple(v)] for v in np.split(d,3)]
def actual(o,t):
    a0,z=price(o),price(t)
    return z>a0 if a0 is not None and z is not None else None
train=[];L=[]
for o in range(1388534400,cap-2*86400,86400):
    x=token(o);l=actual(o,o+86400)
    if x is not None and l is not None:train.append(x);L.append(l)
D=defaultdict(list)
for x in train:
    for k,j in x:D[k].append(j)
U={k:np.mean(v,axis=0) for k,v in D.items()};global_mean=np.mean([v for vs in D.values() for v in vs],axis=0);m=len(U)
r=np.load(ref);tt=r['t'];assert (tt>=cap).all() and (tt<end).all() and np.all(tt%86400==0)
Y=r['y'].astype(bool);Q=r['additive']>r['prior']
test=[];ix=[];check=0
for j,t in enumerate(tt):
    o=int(t)-86400;x=token(o);q=actual(o,t)
    if q is not None:assert q==Y[j];check+=1
    if x is not None:test.append(x);ix.append(j)
ix=np.array(ix);y=Y[ix];q=Q[ix]
def cols(name,x):
    basic=[u for k,_ in x for u in k]
    if name=='simple':return basic
    return basic+[u for k,v in x for u in (v if name=='radius' else U.get(k,global_mean))]
def ba(p,b):return sum(float(np.mean(p[b==i]==i)) for i in (0,1))/2
out=dict(n=len(y),n_train=len(L),label_check=check,ref=ba(q,y),global_ref=ba(Q,Y),nkeys=m,
         test_fallback=sum(k not in U for x in test for k,v in x),test_split_groups=sum(len(set(D[k]))>1 for x in test for k,v in x),pins=pins,arms={})
for name in ('simple','radius','train_conditional'):
    X=np.asarray([cols(name,x) for x in train]);T=np.asarray([cols(name,x) for x in test])
    sc=StandardScaler().fit(X);M=LogisticRegression(C=1,max_iter=500,tol=1e-8).fit(sc.transform(X),L)
    pp=M.predict_proba(sc.transform(T))[:,1];p=pp>.5;F=Q.copy();F[ix]=p
    out['arms'][name]=dict(ba=ba(p,y),glob=ba(F,Y),brier=float(((pp-y)**2).mean()),repair=int((~(q==y)&(p==y)).sum()),harm=int(((q==y)&~(p==y)).sum()))
print(json.dumps(out))
