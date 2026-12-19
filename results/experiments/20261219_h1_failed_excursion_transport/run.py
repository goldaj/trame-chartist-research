from pathlib import Path
import numpy as np
from decimal import Decimal as D
import json,hashlib
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler

H=3600
def dt(s):return int(np.datetime64(s,'s').astype(int))
F={}; E={}; hashes={}
def add(B,p):
 raw=p.read_bytes(); hashes[p.stem]=hashlib.sha256(raw).hexdigest()
 x=json.loads(raw)['data']; assert x['pair']=='BTC/USD'
 for r in x['ohlc']:
  o,h,l,c=(D(r[k]) for k in ('open','high','low','close'))
  t=int(r['timestamp'])+H
  assert t%H==0 and t not in B and all(v.is_finite() for v in (o,h,l,c)) and 0<l<=min(o,c)<=max(o,c)<=h
  B[t]=(o,h,l,c)
for p in sorted(Path('.').glob('trame-btc-h1-2018*/hourly/2018-*.json')):add(F,p)
for p in sorted(Path('trame-h1-native-four.jhYL0J').glob('2019-*.json')):add(E,p)
assert sorted(F)==list(range(dt('2018-01-01')+H,dt('2019-01-01')+H,H))
assert len(E)==24*122
def support(t,B):
 return all(t-j*H in B for j in (0,1,2,3,26,27))
def feats(B,t):
 o,h,l,c=B[t-2*H];prev=B[t-3*H]
 f=[np.log(float(c/prev[3])),np.log(float(h/l)),float((c-l)/(h-l)) if h>l else .5,np.log(float(o/prev[3]))]
 def signals(i):
  o,h,l,c=B[i]; q=B[i-H]
  return [h>q[1],l<q[2],c>q[1],c<q[2]]
 s=signals(t-2*H)
 return [f,f+s[:2],f+s,f+signals(t-26*H)]
def labels(B,ts):return np.array([B[t][3]>B[t-H][3] for t in ts])
Tf=[t for t in sorted(F) if t<dt('2019-01-01') and support(t,F)]
p=Path('trame-checkpoint-recovery-20261219/exotic115/private_predictions.npz')
assert hashlib.sha256(p.read_bytes()).hexdigest()=='a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01'
with np.load(p,allow_pickle=False) as z:
 ix=[i for i,t in enumerate(z['t']) if t<dt('2020-01-01') and support(t,E)]
 t=z['t'][ix]; y=z['y'][ix]; cut=z['cut'][ix]>z['prior'][ix]
 assert np.array_equal(y,labels(E,t))
assert len(y)>2700 and len(Tf)>8700
f=labels(F,Tf)
Zf=list(zip(*(feats(F,t) for t in Tf))); Ze=list(zip(*(feats(E,t) for t in t)))
def model(x,y,z):
 sc=StandardScaler().fit(x)
 return LogisticRegression(C=1,solver='lbfgs',max_iter=1000).fit(sc.transform(x),y).predict_proba(sc.transform(z))[:,1]>.5
pred=dict(zip(('native','touch','held','stale'),[model(x,f,z) for x,z in zip(Zf,Ze)]))
_,blocks=np.unique((t-H)//(24*H),return_inverse=True)
K=int(blocks.max())+1
idx=np.random.default_rng(20261219).integers(0,K,(2000,K))
def ba(p,q):
 return 50*(np.mean(p[q])+np.mean(~p[~q]))
def pair(p,b):
 u=p.astype(int)-b.astype(int)
 a,both,c,d=np.array([np.bincount(blocks,weights=w,minlength=K) for w in (y,~y,u*y,-u*~y)])[:,idx].sum(2)
 assert min(a.min(),both.min())>0
 return [int(((p==y)&(b!=y)).sum()),int(((p!=y)&(b==y)).sum()),round(float(np.quantile(50*(c/a+d/both),.05)),5)]
out={'fit':len(f),'eval':len(y),'blocks':K,'hashes':hashes,'cut':ba(cut,y),'models':{k:dict(ba=ba(p,y),vs_cut=pair(p,cut),vs_touch=pair(p,pred['touch']),vs_native=pair(p,pred['native'])) for k,p in pred.items()}}
print(json.dumps(out,sort_keys=True))
