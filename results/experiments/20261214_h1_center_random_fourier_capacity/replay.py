import sys,csv,gzip,hashlib,json,math
from pathlib import Path
from datetime import datetime
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
R=Path(sys.argv[1])
P={2020:'cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532',2021:'3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70'}
C=1609459200;E=1640995200;A=1577836800
def hash(f):return hashlib.sha256(f.read_bytes()).hexdigest()
F=R/'exotic54/private_predictions.npz';assert hash(F)=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
z=np.load(F);t=z['t'];assert (t<E).all() and (t%3600==0).all() and (np.diff(t)>0).all()
y=z['y'].astype(bool);cut=z['cut']>z['prior'];O=t-3600
B={}
for yr,h in P.items():
 f=R/f'input/BTCUSD_bitstamp_1min_{yr}.csv.gz';assert hash(f)==h
 with gzip.open(f,'rt') as s:
    for row in csv.DictReader(s):
       a=int(datetime.fromisoformat(row['datetime_utc']).timestamp())
       assert A<=a<E and a%60==0
       if a+60>=E:continue
       k=a-a%3600
       n,op,close,valid=B.get(k,(0,[],[],True))
       if n%5==0: op.append(float(row['open']))
       if n%5==4: close.append(float(row['close']))
       B[k]=(n+1,op,close,valid and (a-k)//60==n)
def parse(q):
 n=[0,0];s=[0,0];p=0;begin=0;out=[]
 for i,x in enumerate(q,1):
    if not x:continue
    j=int(x>0);n[j]+=1;s[j]+=i-begin
    if min(n)<2:continue
    u=int(np.sign(s[1]*n[0]-s[0]*n[1]))
    if u and p and u!=p:
       out.append((i,u));n=[0,0];s=[0,0];p=0;begin=i
    elif u:p=u
 return [len(out),out[0][0] if out else 0,out[-1][1] if out else 0,len(q)-begin]
assert parse([-1,-1,1,1,-1,-1,-1,-1,-1,-1,-1,-1])[1]==7
def features(o):
 n,op,cl,g=B.get(o-7200,(0,[],[],False))
 if n!=60 or not g:return None
 w=np.log(np.asarray(cl)/op);q=np.sign(w).astype(int);r=np.random.default_rng(o//3600+9137).permutation(q)
 return np.r_[sum(q>0),sum(q<0),sum(q[1:]!=q[:-1]),w.sum(),np.abs(w).mean(),w.std(),parse(q),parse(r)]
F=[];I=[]
for j,o in enumerate(O):
 v=features(int(o))
 if v is not None:F.append(v);I.append(j)
I=np.array(I);F=np.array(F);m=t[I]<C;tt=O[I]>=C;ev=O>=C
def ba(p,q):return sum(float(np.mean(p[q==c]==c)) for c in (0,1))/2
q=cut[I][tt];l=y[I][tt]
out=dict(n=int(sum(tt)),monitor=int(sum(ev)),train=int(sum(m)),ref=ba(q,l),parent_ref=ba(cut[ev],y[ev]),global_ref=ba(cut,y),tokens=int(sum(F[tt][:,6]>0)),pseudo=int(sum(F[tt][:,10]>0)),pins=P,arms={})
from time import perf_counter
def trial(xtrain,xtest):
 sc=StandardScaler().fit(xtrain);u=sc.transform(xtrain);v=sc.transform(xtest)
 no=u.shape[1];r=np.random.default_rng(61126)
 proj=r.normal(0,np.sqrt(2/no),size=(no,128)); phase=r.uniform(0,2*np.pi,size=128)
 for code,n in [('linear',0),('rff32',32),('rff128',128)]:
    started=perf_counter()
    if n:
       ut=np.cos(u@proj[:,:n]+phase[:n])*np.sqrt(2/n)
       vt=np.cos(v@proj[:,:n]+phase[:n])*np.sqrt(2/n)
    else:ut,vt=u,v
    clf=LogisticRegression(C=1,max_iter=500,tol=1e-8).fit(ut,y[I][m])
    pr=clf.predict_proba(vt)[:,1]
    yield code,pr,perf_counter()-started
for name,cols in [('simple',range(6)),('ordered',range(10)),('permuted',list(range(6))+list(range(10,14)))]:
 x=F[:,cols];v={}
 for typ,p,elapsed in trial(x[m],x[tt]):
    h=p>.5
    v[typ]=dict(ba=ba(h,l),brier=float(np.square(p-l).mean()),repair=int(sum((h==l)&(q!=l))),harm=int(sum((h!=l)&(q==l))),elapsed=elapsed)
 out['arms'][name]=v
assert abs(out['arms']['ordered']['linear']['ba']-.507145796792885)<1e-12
print(json.dumps(out))
