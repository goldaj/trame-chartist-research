import csv,sys,json,hashlib
from pathlib import Path
from datetime import datetime
import numpy as np
from sklearn.linear_model import LogisticRegression 
from sklearn.preprocessing import StandardScaler
R=Path(sys.argv[1]); C=1546300800; E=1640995200
def hash(f):return hashlib.sha256(f.read_bytes()).hexdigest()
F=R/'exotic54/private_predictions.npz';assert hash(F)=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
z=np.load(F);t=z['t'];assert (t<E).all() and (np.diff(t)>0).all() and (t%3600==0).all()
O=t-3600; y=z['y'].astype(bool); p=z['cut']; prior=z['prior']; cut=p>prior
from datetime import timedelta,time
from zoneinfo import ZoneInfo
from sklearn.metrics import roc_auc_score
W=Path(sys.argv[2])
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
ix=np.searchsorted(available,O,side='right')-1
assert np.all(available[ix[ix>=0]]<=O[ix>=0])
tr=(t<C)&(ix>=1); ev=O>=C; ok=ix>=1; te=ev&ok
assert sum(tr)>17000 and sum(te)>26000
hist=available<C;b,inter=np.polyfit(x[hist],v[hist],1);r=v-(inter+b*x)
def logit(q):q=np.clip(q,1e-8,1-1e-8);return np.log(q/(1-q))
def ba(p,q):return sum(float(np.mean(p[q==c]==c)) for c in (0,1))/2
YY=y[ev]; T=cut[ev]; O0=O[ev]; OY=O0.astype('datetime64[s]').astype('datetime64[Y]')
M=O0.astype('datetime64[s]').astype('datetime64[M]'); groups=[np.flatnonzero(M==j) for j in np.unique(M)]
out=dict(train=int(sum(tr)),matched=int(sum(te)),monitor=int(sum(ev)),beta=b,current_ref=ba(T,YY),ref_brier=float(np.square(p[te]-y[te]).mean()),clocks={})
for lag in [0,1]:
 j=np.maximum(ix-lag,0); assert np.all(available[j[ok]]<=O[ok])
 X=np.column_stack([logit(p)-logit(prior),(O-available[j])/86400,x[j],r[j]])
 arms={};preds={}
 for a,k in [('cut_margin',1),('age',2),('vix',3),('vvix_increment',4)]:
  F=X[:,:k]; sc=StandardScaler().fit(F[tr]);model=LogisticRegression(C=.1,max_iter=150).fit(sc.transform(F[tr]),y[tr]);p1=model.predict_proba(sc.transform(F[te]))[:,1]
  pred=cut.copy();pred[te]=p1>.5; q=pred[ev];preds[a]=q
  arms[a]=dict(ba=ba(q,YY),brier=float(np.square(p1-y[te]).mean()),repair=int(sum((T!=YY)&(q==YY))),harm=int(sum((T==YY)&(q!=YY))),years={str(yr):[ba(q[OY==yr],YY[OY==yr]),ba(T[OY==yr],YY[OY==yr])] for yr in np.unique(OY)})
 rng=np.random.default_rng(141045); dd=[]
 for draw in rng.integers(len(groups),size=(4096,len(groups))):
  i=np.concatenate([groups[g] for g in draw]); z=YY[i]
  w=ba(preds['vvix_increment'][i],z)
  dd.append([w-ba(x[i],z) for x in (T,preds['vix'],preds['age'])])
 out['clocks'][lag]=dict(arms=arms,q05=np.quantile(dd,.05,axis=0).tolist(),q95=np.quantile(dd,.95,axis=0).tolist())
print(json.dumps(out))
