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
from scipy.special import expit
from scipy.optimize import minimize
I=[];X0=[];V0=[]
for i,o in enumerate(O):
 ix=range(o-25*3600,o-3600,3600)
 if not all(j in B and j in U for j in ix):continue
 assert ix[-1]+3600==o-3600
 arr=np.array([[B[j],U[j]] for j in ix])
 g=np.sign(arr[12:]);X0.append([*np.mean(g,axis=0),float(np.mean(g[:,0]*g[:,1]))])
 V0.append(np.log(np.maximum(arr.reshape(2,12,2).std(axis=1),1e-8)))
 I.append(i)
I=np.array(I);X0=np.array(X0);V0=np.array(V0)
train=t[I]<C; test=O[I]>=C; mon=O>=C; k=I[test]
assert sum(train)>8300 and sum(test)>8300
g=V0[train,1];b,a=np.polyfit(g[:,0],g[:,1],1)
def vol(j):
 r=V0[:,j,1]-a-b*V0[:,j,0];v=V0[:,j,0]
 return np.column_stack([v,r]),r
V,R=vol(1);Q,L=vol(0)
W={'socle':X0,'linear':np.column_stack([X0,V]),'observed':np.column_stack([X0,V,X0[:,:2]*R[:,None]]),'delayed':np.column_stack([X0,Q,X0[:,:2]*L[:,None]])}
def logit(q):q=np.clip(q,1e-10,1-1e-10);return np.log(q/(1-q))
def ba(p,q):return sum(float(np.mean(p[q==c]==c)) for c in (0,1))/2
YY=y[mon]; T=cut[mon]; O0=O[mon]; M=O0.astype('datetime64[s]').astype('datetime64[M]')
groups=[np.flatnonzero(M==j) for j in np.unique(M)]
out=dict(train=int(sum(train)),matched=int(sum(test)),monitor=int(sum(mon)),ref=ba(T,YY),ref_brier=float(np.square(z['cut'][mon]-YY).mean()),
    beta=float(b),residual_new_sign_diff=int(sum(R[test]*L[test]<0)),arms={})
p=z['cut'];prior=z['prior']; P0=logit(p);preds={}
for name,F in W.items():
 F=F/F[train].std(axis=0);U=F[train];o0=P0[I[train]];Y=y[I[train]]
 def loss(beta):
  l=o0+U@beta
  return float(np.mean(np.logaddexp(0,l)-Y*l)+.01*np.square(beta).sum()),(U.T@(expit(l)-Y))/len(Y)+.02*beta
 fit=minimize(loss,np.zeros(F.shape[1]),method='BFGS',jac=True,tol=1e-8)
 assert fit.success or np.linalg.norm(fit.jac)<1e-6
 delta=F[test]@fit.x;P1=p.copy();P1[k]=expit(P0[k]+delta);P1[k[delta==0]]=p[k[delta==0]]
 q=P1[mon]>prior[mon];preds[name]=q
 out['arms'][name]=dict(ba=ba(q,YY),brier=float(np.square(P1[mon]-YY).mean()),repair=int(sum((T!=YY)&(q==YY))),harm=int(sum((T==YY)&(q!=YY))),beta=fit.x.tolist())
rng=np.random.default_rng(141135);dd=[]
for draw in rng.integers(len(groups),size=(4096,len(groups))):
 i=np.concatenate([groups[g] for g in draw]); l=YY[i]
 a=ba(preds['observed'][i],l);dd.append([a-ba(v[i],l) for v in (T,preds['linear'],preds['delayed'])])
out['q05']=np.quantile(dd,.05,axis=0).tolist();out['q95']=np.quantile(dd,.95,axis=0).tolist()
print(json.dumps(out))
