import csv,gzip,hashlib,itertools,json,sys
from pathlib import Path
from datetime import datetime
import numpy as np
from scipy.special import expit
from scipy.optimize import minimize
R=Path(sys.argv[1]); H=3600; A=1483228800; E=1640995200; C=1546300800
P={2017:'4c215e549bc5898ef52f299332baf65753384ffa19bd0163ec3b8a3eb3927c5e',2018:'5d545a64fe6358f7fad25c60086f91753318c8cff5c213f6dee929efc8eec822',2019:'0398e6c1e3989710b5354a32f1da76c6db47cc965e6c0d34a40578f799665e8c',2020:'cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532',2021:'3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70'}
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
F=R/'exotic54/private_predictions.npz';assert sha(F)=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
z=np.load(F);t=z['t'];assert (t<E).all() and (np.diff(t)>0).all() and (t%H==0).all()
O=t-H; y=z['y'].astype(bool); p=z['cut']; prior=z['prior']; cut=p>prior
D={}
from sklearn.linear_model import LogisticRegression 
from sklearn.preprocessing import StandardScaler
K=H//2
for yr,h in P.items():
 f=R/'input'/f'BTCUSD_bitstamp_1min_{yr}.csv.gz';assert sha(f)==h
 with gzip.open(f,'rt') as s:
  for row in csv.DictReader(s):
   a=int(datetime.fromisoformat(row['datetime_utc']).timestamp());assert A<=a<E and a%60==0
   if a+60>=E:continue
   k=a-a%K;n,o,z,lo,hi,up,g=D.get(k,(0,None,None,np.inf,0.,0,True))
   O0=float(row['open']);C0=float(row['close'])
   D[k]=(n+1,O0 if not n else o,C0,min(lo,float(row['low'])),max(hi,float(row['high'])),up+int(C0>O0),g and (a-k)//60==n)
D={j:(o,z,lo,hi,up) for j,(n,o,z,lo,hi,up,g) in D.items() if n==30 and g}
def logit(q):q=np.clip(q,1e-10,1-1e-10);return np.log(q/(1-q))
X=[];L=[];idx=[];mismatches=0
for i,o in enumerate(O):
 ii=range(o-6*K,o-2*K,K);kk=[o-K,o,o+K]
 if not all(j in D for j in (*ii,*kk)):continue
 a,b,c=(D[j][1] for j in kk); d=int(c>a)
 if d!=int(y[i]):mismatches+=1;continue
 history=np.array([D[j] for j in ii]);assert len(history)==4 and ii[-1]+K==o-H
 arr=[]
 for op,cl,lo,hi,up in history:
  arr.extend([np.log(cl/op),np.log(hi/lo),up/30])
 arr.append(float(logit(p[i])-logit(prior[i])))
 X.append(arr);L.append(4*int(b>a)+2*int(c>b)+d);idx.append(i)
eligible=len(idx)+mismatches
if mismatches/max(1,eligible)>.001:
 print(json.dumps(dict(gate='endpoint_mismatch',n=eligible,mismatch=mismatches)));sys.exit(0)
I=np.array(idx);X=np.array(X);L=np.array(L);assert np.array_equal(L%2,y[I].astype(int))
tr=t[I]<C; test=O[I]>=C; ev=O>=C; it=I[test]
assert sum(tr)>17000 and sum(test)>25500
def ba(p,q):return sum(float(np.mean(p[q==c]==c)) for c in (0,1))/2
YY=y[ev]; T=cut[ev]; O0=O[ev]; M=O0.astype('datetime64[s]').astype('datetime64[M]')
groups=[np.flatnonzero(M==j) for j in np.unique(M)]
out=dict(train=int(sum(tr)),matched=int(sum(test)),monitor=int(sum(ev)),mismatch=mismatches,ref=ba(T,YY),ref_brier=float(np.square(p[ev]-YY).mean()),
 mixed_train=int(sum(tr&((L//4)!=(L%4//2)))),mixed_test=int(sum(test&((L//4)!=(L%4//2)))),train_classes={int(c):int(sum(L[tr]==c)) for c in np.unique(L[tr])},arms={})
sc=StandardScaler().fit(X[tr]);U=sc.transform(X[tr]);V=sc.transform(X[test]);preds={};D0={}
for k,target in [('binary',y[I]),('path',L)]:
 model=LogisticRegression(C=.1,max_iter=150).fit(U,target[tr]); pp=model.predict_proba(V)
 qn=pp[:,model.classes_.astype(int)%2==1].sum(axis=1)
 D0[k]=qn
 P1=p.copy();P1[it]=qn
 a=cut.copy();a[it]=qn>.5; q=a[ev];preds[k]=q
 out['arms'][k]=dict(ba=ba(q,YY),brier=float(np.square(P1[ev]-YY).mean()),repair=int(sum((T!=YY)&(q==YY))),harm=int(sum((T==YY)&(q!=YY))))
out['prediction_diff']=int(sum(preds['path']!=preds['binary']))
assert out['mismatch']==0 and out['arms']['path']['ba']==0.5562423859232805 and out['arms']['binary']['ba']==0.5556228286505591 and sum(tr)==17516 and len(it)==26279
delta=logit(D0['path'])-logit(D0['binary'])
out['contrast_range_quantiles']=np.quantile(delta,[.05,.5,.95]).tolist()
out['head_direction_disagreement']=int(sum((D0['path']>.5)!=(D0['binary']>.5)))
def compare(sign):
 pp=p.copy();pp[it]=expit(logit(p[it])+sign*delta);pp[it[delta==0]]=p[it[delta==0]]
 q=pp[ev]>prior[ev]
 return q,dict(ba=ba(q,YY),brier=float(np.square(pp[ev]-YY).mean()),repair=int(sum((T!=YY)&(q==YY))),harm=int(sum((T==YY)&(q!=YY))),n=int(sum(q!=T)))
a,out['contrast']=compare(1);b,out['inverted_witness']=compare(-1)
rng=np.random.default_rng(141115); dd=[]
for dr in rng.integers(len(groups),size=(4096,len(groups))):
 i=np.concatenate([groups[g] for g in dr]); z=YY[i]
 w=ba(a[i],z)
 dd.append([w-ba(x[i],z) for x in (T,b)])
out['q05']=np.quantile(dd,.05,axis=0).tolist();out['q95']=np.quantile(dd,.95,axis=0).tolist()
print(json.dumps(out))
