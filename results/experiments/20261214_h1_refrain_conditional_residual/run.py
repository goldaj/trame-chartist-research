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
for yr,h in P.items():
 f=R/'input'/f'BTCUSD_bitstamp_1min_{yr}.csv.gz';assert sha(f)==h
 with gzip.open(f,'rt') as s:
  for row in csv.DictReader(s):
   a=int(datetime.fromisoformat(row['datetime_utc']).timestamp());assert A<=a<E and a%60==0
   if a+60>=E:continue
   k=a-a%H;n,o,z,g=D.get(k,(0,None,None,True))
   D[k]=(n+1,float(row['open']) if not n else o,float(row['close']),g and (a-k)//60==n)
D={j:int(z>o) if z!=o else -1 for j,(n,o,z,g) in D.items() if n==60 and g}
def desc(a,b):
 d=[int(x!=y) for x,y in zip(a,b)]
 x=run=0
 for u in d:
  run=run+1 if u else 0;x=max(x,run)
 return (sum(a),sum(a[j]!=a[j-1] for j in range(1,6)),sum(d)),x
S=list(itertools.product((0,1),repeat=6));G={}
for b in S:
 for a in S:
  k,r=desc(a,b);G.setdefault((b,k),[]).append(r)
features=[];J=[]
for i,o in enumerate(O):
 ix=range(o-13*H,o-H,H)
 if not all(j in D and D[j]>=0 for j in ix):continue
 w=[D[j] for j in ix];b=tuple(w[6:]);k,r=desc(w[:6],b)
 u=G[b,k];pick=np.random.default_rng(int(o//H)+141110).integers(len(u))
 features.append([*(2*np.asarray(b)-1),k[0]/6,k[1]/5,k[2]/6,(r-np.mean(u))/6,(u[pick]-np.mean(u))/6,r/6]);J.append(i)
J=np.array(J);X=np.array(features)
tr=t[J]<C; test=O[J]>=C; ev=O>=C
i0=J[test];assert sum(tr)>15000 and sum(test)>25000
def logit(q):q=np.clip(q,1e-10,1-1e-10);return np.log(q/(1-q))
def ba(p,q):return sum(float(np.mean(p[q==c]==c)) for c in (0,1))/2
YY=y[ev]; T=cut[ev]; O0=O[ev];M=O0.astype('datetime64[s]').astype('datetime64[M]')
groups=[np.flatnonzero(M==j) for j in np.unique(M)]
out=dict(train=int(sum(tr)),matched=int(sum(test)),monitor=int(sum(ev)),ref=ba(T,YY),ref_brier=float(np.square(p[ev]-YY).mean()),feature_diff=int(sum(X[test,9]!=X[test,10])),arms={})
out["observed_nonzero"]=int(sum(X[test,9]!=0));out["control_nonzero"]=int(sum(X[test,10]!=0));X=X/X[tr].std(axis=0); preds={}
for name,cols in [('raw',[11]),('observed',[9]),('placebo',[10])]:
 W=X[:,cols];U=W[tr];o0=logit(p[J[tr]]);Y=y[J[tr]]
 def loss(beta):
  l=o0+U@beta
  return float(np.mean(np.logaddexp(0,l)-Y*l)+.01*np.square(beta).sum()),(U.T@(expit(l)-Y))/len(Y)+.02*beta
 fit=minimize(loss,np.zeros(len(cols)),method='BFGS',jac=True,tol=1e-8)
 assert fit.success or np.linalg.norm(fit.jac)<1e-6
 P1=p.copy();P1[i0]=expit(logit(p[i0])+W[test]@fit.x)
 delta=W[test]@fit.x;P1[i0[delta==0]]=p[i0[delta==0]]
 q=P1[ev]>prior[ev];preds[name]=q
 out['arms'][name]=dict(ba=ba(q,YY),brier=float(np.square(P1[ev]-YY).mean()),repair=int(sum((T!=YY)&(q==YY))),harm=int(sum((T==YY)&(q!=YY))))
out['prediction_diff']=int(sum(preds['observed']!=preds['placebo']))
rng=np.random.default_rng(141110); dd=[]
for draw in rng.integers(len(groups),size=(4096,len(groups))):
 i=np.concatenate([groups[g] for g in draw]); z=YY[i]
 w=ba(preds['observed'][i],z)
 dd.append([w-ba(x[i],z) for x in (T,preds['raw'],preds['placebo'])])
out['q05']=np.quantile(dd,.05,axis=0).tolist();out['q95']=np.quantile(dd,.95,axis=0).tolist()
print(json.dumps(out))
