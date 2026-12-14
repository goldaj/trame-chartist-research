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
F=R/'daily39/private_predictions.npz';assert hash(F)=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
z=np.load(F);t=z['t'];assert (t<E).all() and (t%86400==0).all() and (np.diff(t)>0).all()
y=z['y'].astype(bool);cut=z['additive']>z['prior'];O=t-86400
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
import io,zipfile
B={k:math.log(cl[-1]/op[0]) for k,(n,op,cl,g) in B.items() if n==60 and g}
PINS=[];U={};bad=0
EXTRA=Path(sys.argv[2]) if len(sys.argv)>2 else None
paths=sorted((R/'triangle864_sources').glob('ETHUSDT-1h-2021-??.zip'))
if EXTRA:
    assert EXTRA.name=='ETHUSDT-1h-2021-07.zip' and hash(EXTRA)=='7048eb9eec2a091a3550f16870b93165eb21885ba6e217dac28682aebf248241'
    paths.append(EXTRA)
paths+=sorted((R/'exotic798/source').glob('ETHUSDT-1h-2020-??.zip'))
for f in paths:
 h,n=Path(str(f)+'.CHECKSUM').read_text().split();assert n==f.name and hash(f)==h
 PINS.append([n,h])
 with zipfile.ZipFile(f) as q:
    for row in csv.reader(io.TextIOWrapper(q.open(q.namelist()[0]))):
        if row[0]=='open_time':continue
        k,e=int(row[0]),int(row[6])
        if not(A*1000<=k<E*1000 and k%3600000==0 and e-k==3599999):bad+=1;continue
        assert k//1000 not in U
        U[k//1000]=math.log(float(row[4])/float(row[1]))
assert len(PINS)==24 and EXTRA
def feats(o):
 k=list(range(o-25*3600,o-3600,3600));assert len(k)==24 and k[-1]+3600==o-3600
 if any(i not in U or i not in B for i in k):return None
 x=np.array([[B[i],U[i]] for i in k]);q=np.sign(x).astype(int)+1
 p=np.random.default_rng(o//86400+20812).permutation(len(q))
 return q,q[p]
F=[];I=[]
for j,o in enumerate(O):
 v=feats(int(o))
 if v is not None:F.append(v);I.append(j)
I=np.array(I);F=np.array(F);m=t[I]<C;tt=O[I]>=C;ev=O>=C
assert 330<=sum(m)<366 and 345<=sum(tt)<=365
def ba(p,q):return sum(float(np.mean(p[q==c]==c)) for c in (0,1))/2
q=cut[I][tt];l=y[I][tt]; ym=y[I][m]
out=dict(n=int(sum(tt)),monitor=int(sum(ev)),train=int(sum(m)),ref=ba(q,l),parent_ref=ba(cut[ev],y[ev]),global_ref=ba(cut,y),pins=P,ethpins=PINS,bad_eth=bad,arms={})
def iid(tr,te,k):
 cnt=np.bincount(tr.ravel(),minlength=k)+1
 return np.log(cnt/cnt.sum())[te].sum(axis=1)
def markov(tr,te,k):
 start=np.bincount(tr[:,0],minlength=k)+1
 counts=np.bincount((tr[:,:-1]*k+tr[:,1:]).ravel(),minlength=k*k).reshape(k,k)+1
 lp=np.log(counts/counts.sum(axis=1,keepdims=True))
 return np.log(start/start.sum())[te[:,0]]+lp[te[:,:-1],te[:,1:]].sum(axis=1)
Y=y[ev]; T=cut[ev]; V=O[ev]; D={}
K=V>=1625097600
S=F[:,0]; mm=np.isin(V,O[I][tt])
for name in ['btc_iid','factorized']:
  LL=[]
  for label in (False,True):
    a0=m&(y[I]==label)
    LL.append(sum(iid(S[a0,:,j],S[tt,:,j],3) for j in range(1 if name=='btc_iid' else 2)))
  p=1/(1+np.exp(np.clip(LL[0]-LL[1],-700,700))); P=T.copy(); P[mm]=p>.5
  D[name]=P!=T
from datetime import timedelta,time
from zoneinfo import ZoneInfo
from sklearn.metrics import roc_auc_score
W=Path(sys.argv[3])
P={}
for name,hashv in [
 ('VIX','1e3016ca9fa8cc0e5b51e981d0fabd8ab3bf9e4baab0e810187059c0be0a064d'),
 ('VVIX','01c567b4054bae16a98b1ea71cb1aac71dee45f84ef8cab24cce8dd145e72317')]:
 f=W/(name+'_2017_2021.csv'); assert hash(f)==hashv
 with f.open() as s:P[name]={d:float(v) for d,v in csv.reader(s)}
d=sorted(P['VIX']);assert set(d)==set(P['VVIX']) and len(d)==1259 and max(d)<'2022-01-01'
x,v=[np.diff(np.log([P[n][j] for j in d])) for n in ('VIX','VVIX')];d=d[1:]
tz=ZoneInfo('America/New_York')
available=np.array([int(datetime.combine(datetime.fromisoformat(j).date()+timedelta(days=1),time(0),tz).timestamp()) for j in d])
ix=np.searchsorted(available,V,side='right')-1
assert min(ix)>2 and np.all(available[ix]<=V)
hist=np.array(d)<'2020-01-01'; b,inter=np.polyfit(x[hist],v[hist],1); r=v-(inter+b*x)
union=D['btc_iid']|D['factorized']; meta=union&(V+86400<1625097600);test=union&K
Ymeta=(Y!=T)
def score(w):
 p=T^w; return dict(ba=ba(p[K],Y[K]),n=int(sum(w)),repair=int(sum(w&Ymeta)),harm=int(sum(w&~Ymeta)))
out=dict(n=int(K.sum()),train=int(sum(meta)),test=int(sum(test)),refs=score(np.zeros_like(K)),oracle=score(test&Ymeta),beta=float(b),clocks={})
for lag in [0,1]:
 j=ix-lag; assert np.all(available[j]<=V)
 X=np.column_stack([D['btc_iid'],D['factorized'],T,(V-available[j])/86400,x[j],r[j]])
 arms={};rng=np.random.default_rng(141044)
 for a,k in [('age',4),('vix',5),('vvix_increment',6)]:
  F=X[:,:k]; sc=StandardScaler().fit(F[meta]);model=LogisticRegression(C=.1,max_iter=150).fit(sc.transform(F[meta]),Ymeta[meta]);p=model.predict_proba(sc.transform(F[test]))[:,1]
  swaps=test.copy();swaps[test]=p>.5
  c=score(swaps);c['auc']=float(roc_auc_score(Ymeta[test],p))
  rr=[]; eligible=np.flatnonzero(test)
  for _ in range(1024):
   w=np.zeros_like(K);w[rng.choice(eligible,size=c['n'],replace=False)]=1;rr.append(score(w)['ba'])
  c['random_median']=float(np.median(rr)); c['random_fraction_ge']=float(np.mean(np.asarray(rr)>=c['ba']))
  arms[a]=c
 out['clocks'][lag]=arms
print(json.dumps(out))
