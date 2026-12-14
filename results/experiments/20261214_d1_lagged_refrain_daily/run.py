import csv,gzip,hashlib,itertools,json,sys
from pathlib import Path
from datetime import datetime
import numpy as np
from scipy.special import expit
from scipy.optimize import minimize
R=Path(sys.argv[1]); H=86400; A=1483228800; E=1640995200; C=1546300800
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
F=R/'daily39/private_predictions.npz';assert sha(F)=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
z=np.load(F);t=z['t'];assert (t<E).all() and (np.diff(t)>0).all() and (t%H==0).all()
O=t-H; y=z['y'].astype(bool); p=z['additive']; prior=z['prior']; cut=p>prior
D={int(k):int(l) for k,l in zip(t,y)} # closed daily up/non-up labels, use only time-qualified lagged entries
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
features=[];J=[]; hold=[]
for i,o in enumerate(O):
 ix=range(o-12*H,o,H);assert ix[-1]==o-H
 if not all(j in D and D[j]>=0 for j in ix):continue
 w=[D[j] for j in ix];b=tuple(w[6:]);k,r=desc(w[:6],b)
 u=G[b,k];pick=np.random.default_rng(int(o//H)+141107).integers(len(u))
 features.append([*(2*np.asarray(b)-1),k[0]/6,k[1]/5,k[2]/6,r/6,u[pick]/6]);J.append(i);hold.append((b,k,r))
J=np.array(J);X=np.array(features)
tr=t[J]<C; test=O[J]>=C; ev=O>=C
i0=J[test];assert sum(tr)>700 and sum(test)>1050
groups0={}
for flag,(b,k,r) in zip(tr,hold):
 if flag:groups0.setdefault((b,k),set()).add(r)
split=sum(len(v)>1 for v in groups0.values())
if not split:
 print(json.dumps(dict(gate='no_split_on_train',classes=len(groups0))));sys.exit(0)
def logit(q):q=np.clip(q,1e-10,1-1e-10);return np.log(q/(1-q))
def ba(p,q):return sum(float(np.mean(p[q==c]==c)) for c in (0,1))/2
YY=y[ev]; T=cut[ev]; O0=O[ev];M=O0.astype('datetime64[s]').astype('datetime64[M]')
groups=[np.flatnonzero(M==j) for j in np.unique(M)]
out=dict(train_classes=len(groups0),train_split=split,train=int(sum(tr)),matched=int(sum(test)),monitor=int(sum(ev)),ref=ba(T,YY),ref_brier=float(np.square(p[ev]-YY).mean()),feature_diff=int(sum(X[test,9]!=X[test,10])),arms={})
X=X/X[tr].std(axis=0); preds={}
for name,cols in [('content',list(range(9))),('observed',list(range(10))),('placebo',[*range(9),10])]:
 W=X[:,cols];U=W[tr];o0=logit(p[J[tr]]);Y=y[J[tr]]
 def loss(beta):
  l=o0+U@beta
  return float(np.mean(np.logaddexp(0,l)-Y*l)+.01*np.square(beta).sum()),(U.T@(expit(l)-Y))/len(Y)+.02*beta
 fit=minimize(loss,np.zeros(len(cols)),method='BFGS',jac=True,tol=1e-8)
 assert fit.success or np.linalg.norm(fit.jac)<1e-6
 P1=p.copy();P1[i0]=expit(logit(p[i0])+W[test]@fit.x)
 q=P1[ev]>prior[ev];preds[name]=q
 out['arms'][name]=dict(ba=ba(q,YY),brier=float(np.square(P1[ev]-YY).mean()),repair=int(sum((T!=YY)&(q==YY))),harm=int(sum((T==YY)&(q!=YY))))
out['prediction_diff']=int(sum(preds['observed']!=preds['placebo']))
rng=np.random.default_rng(141107); dd=[]
for draw in rng.integers(len(groups),size=(4096,len(groups))):
 i=np.concatenate([groups[g] for g in draw]); z=YY[i]
 w=ba(preds['observed'][i],z)
 dd.append([w-ba(x[i],z) for x in (T,preds['content'],preds['placebo'])])
out['q05']=np.quantile(dd,.05,axis=0).tolist();out['q95']=np.quantile(dd,.95,axis=0).tolist()
print(json.dumps(out))
