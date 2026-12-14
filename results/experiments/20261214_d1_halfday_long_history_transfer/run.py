import csv,gzip,hashlib,itertools,json,sys
from pathlib import Path
from datetime import datetime
import numpy as np
from scipy.special import expit
from scipy.optimize import minimize
R=Path(sys.argv[1]); H=3600; A=1388534400; B=1483228800; E=1640995200; C=1546300800
P={2017:'4c215e549bc5898ef52f299332baf65753384ffa19bd0163ec3b8a3eb3927c5e',2018:'5d545a64fe6358f7fad25c60086f91753318c8cff5c213f6dee929efc8eec822',2019:'0398e6c1e3989710b5354a32f1da76c6db47cc965e6c0d34a40578f799665e8c',2020:'cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532',2021:'3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70'}
P.update({2014:'73050e76f337b5dcb6f9580cc02be81847198a2e34a22e94128cbe42ffcbf6e0',2015:'e5b3cc33ea278777052e7ca405eb7d937571df40dd48fe9fd2ae46e69699b8c3',2016:'c8cd9b559355101b5c7d17d55e6334c9c243c022efadb692356f4fb2693d7335'})
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
F=R/'daily39/private_predictions.npz';assert sha(F)=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
z=np.load(F);t=z['t'];assert (t<E).all() and (np.diff(t)>0).all() and (t%(24*H)==0).all()
O=t-24*H; y=z['y'].astype(bool); p=z['additive']; prior=z['prior']; cut=p>prior
old=np.arange(A+3*24*H,B-24*H,24*H);L0=len(old)
assert old.max()<O.min() and O.min()>=B-24*H
O=np.r_[old,O];t=np.r_[old+24*H,t];y=np.r_[np.zeros(L0,dtype=bool),y];p=np.r_[np.full(L0,.5),p];prior=np.r_[np.full(L0,.5),prior];cut=p>prior
D={}
from sklearn.linear_model import LogisticRegression 
from sklearn.preprocessing import StandardScaler
for yr,h in P.items():
 f=R/'input'/f'BTCUSD_bitstamp_1min_{yr}.csv.gz';assert sha(f)==h
 with gzip.open(f,'rt') as s:
  for row in csv.DictReader(s):
   a=int(datetime.fromisoformat(row['datetime_utc']).timestamp());assert A<=a<E and a%60==0
   if a+60>=E:continue
   k=a-a%H;n,o,z,lo,hi,g=D.get(k,(0,None,None,np.inf,0.,True))
   D[k]=(n+1,float(row['open']) if not n else o,float(row['close']),min(lo,float(row['low'])),max(hi,float(row['high'])),g and (a-k)//60==n)
D={j:(o,z,lo,hi) for j,(n,o,z,lo,hi,g) in D.items() if n==60 and g}
def logit(q):q=np.clip(q,1e-10,1-1e-10);return np.log(q/(1-q))
X=[];L=[];idx=[];mismatches=0
for i,o in enumerate(O):
 ii=range(o-49*H,o-H,H)
 kk=[o-H,o+11*H,o+23*H]
 if not all(j in D for j in (*ii,*kk)):continue
 # Check every target hour so missing data is not treated as an observed path.
 if not all(j in D for j in range(o,o+24*H,H)):continue
 a,b,c=(D[j][1] for j in kk); d=int(c>a)
 if i<L0:y[i]=bool(d)
 if d!=int(y[i]):mismatches+=1;continue
 history=np.array([D[j] for j in ii]).reshape(4,12,4)
 arr=[]
 for g in history:
  arr.extend([np.log(g[-1,1]/g[0,0]),np.log(g[:,3].max()/g[:,2].min()),float(np.mean(g[:,1]>g[:,0]))])
 X.append(arr);L.append(4*int(b>a)+2*int(c>b)+d);idx.append(i)
eligible=len(idx)+mismatches
if mismatches/max(1,eligible)>.001:
 print(json.dumps(dict(gate='endpoint_mismatch',n=eligible,mismatch=mismatches)));sys.exit(0)
I=np.array(idx);X=np.array(X);L=np.array(L);assert np.array_equal(L%2,y[I].astype(int))
tr=(t[I]<C)&(O[I]-49*H>=B);ext=t[I]<C; test=O[I]>=C; ev=O>=C; it=I[test]
assert sum(tr)==726 and sum(ext)>1700 and sum(test)==1095
def ba(p,q):return sum(float(np.mean(p[q==c]==c)) for c in (0,1))/2
YY=y[ev]; T=cut[ev]; O0=O[ev]; M=O0.astype('datetime64[s]').astype('datetime64[M]')
groups=[np.flatnonzero(M==j) for j in np.unique(M)]
out=dict(train=int(sum(tr)),ext_train=int(sum(ext)),matched=int(sum(test)),monitor=int(sum(ev)),mismatch=mismatches,ref=ba(T,YY),ref_brier=float(np.square(p[ev]-YY).mean()),arms={})
preds={}
for k0,a0 in [('old',tr),('long',ext)]:
 sc=StandardScaler().fit(X[a0]);U=sc.transform(X[a0]);V=sc.transform(X[test])
 for k,target in [('binary',y[I]),('path',L)]:
  model=LogisticRegression(C=.1,max_iter=150).fit(U,target[a0]); pp=model.predict_proba(V)
  qn=pp[:,model.classes_.astype(int)%2==1].sum(axis=1)
  P1=p.copy();P1[it]=qn
  a=cut.copy();a[it]=qn>.5; q=a[ev];preds[k0,k]=q
  out['arms'][k0+'_'+k]=dict(ba=ba(q,YY),brier=float(np.square(P1[ev]-YY).mean()),repair=int(sum((T!=YY)&(q==YY))),harm=int(sum((T==YY)&(q!=YY))))
out['changes']={}
for k in ('binary','path'):
 a=preds['old',k];b=preds['long',k]
 out['changes'][k]=dict(n=int(sum(a!=b)),repair=int(sum((a!=YY)&(b==YY))),harm=int(sum((a==YY)&(b!=YY))))
rng=np.random.default_rng(141117); dd=[]
for dr in rng.integers(len(groups),size=(4096,len(groups))):
 i=np.concatenate([groups[g] for g in dr]); z=YY[i]
 c={k:ba(v[i],z) for k,v in preds.items()}
 dd.append([c['long',k]-c['old',k] for k in ('binary','path')]+[c['long','path']-ba(T[i],z)])
out['q05']=np.quantile(dd,.05,axis=0).tolist();out['q95']=np.quantile(dd,.95,axis=0).tolist()
print(json.dumps(out))
