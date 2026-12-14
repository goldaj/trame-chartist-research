import datetime as dt, json, hashlib, sys, gzip, csv
from pathlib import Path
import numpy as np
from sklearn.linear_model import LogisticRegression
shas=['432471ba212041fedae0edeceffc18b71eb3cdfd60b2a75a59dd92a2de2e3b60','73050e76f337b5dcb6f9580cc02be81847198a2e34a22e94128cbe42ffcbf6e0','e5b3cc33ea278777052e7ca405eb7d937571df40dd48fe9fd2ae46e69699b8c3','c8cd9b559355101b5c7d17d55e6334c9c243c022efadb692356f4fb2693d7335','3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70','2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383']
paths=list(map(Path,sys.argv[1:]))
assert [hashlib.sha256(p.read_bytes()).hexdigest() for p in paths]==shas
def features(x,v):
 i,j=np.triu_indices(12,k=1)
 def concord(a,b):return (np.sign(a[:,i]-a[:,j])*np.sign(b[:,i]-b[:,j])).mean(axis=1)
 return np.stack((concord(x,v),concord(x,np.roll(v,2,axis=1)),concord(np.abs(x),v),concord(x,np.broadcast_to(np.arange(12),x.shape))),axis=1)
tmp=np.array([[1,2,-1,.5,-2,3,1,-1,-2,3,1,-6]])
vol=np.array([[2,1,1,1,1,1,3,2,2,2,2,2]])
a=features(tmp,vol)
assert a[0,0]!=0 and np.isclose(features(tmp[:,::-1],7*vol[:,::-1])[0,0],a[0,0])
def load(path,y,labels=True):
 st=dt.datetime(y,1,1,tzinfo=dt.timezone.utc)
 n=(dt.datetime(y+1,1,1,tzinfo=dt.timezone.utc)-st).days*1440
 a=np.full((n,3),np.nan)
 with gzip.open(path,'rt') as f:
  for row in csv.DictReader(f):
   t=dt.datetime.fromisoformat(row['datetime_utc'])
   assert t.year==y and t.second==0 and t.utcoffset()==dt.timedelta(0)
   i=int((t-st).total_seconds())//60
   if i==n-1: continue # Do not parse a price closing outside this calendar year.
   assert np.isnan(a[i,0]);a[i]=float(row['open']),float(row['close']),float(row['volume'])
 ok=np.isfinite(a.reshape(-1,1440,3)).all(axis=(1,2))
 a=a.reshape(-1,1440,3)
 r=np.log(a[:,119::120,1]/a[:,::120,0])
 vol=a[:,:,2].reshape(-1,12,120).sum(axis=2)
 v=features(r[:-1],vol[:-1]); valid=ok[:-1]&ok[1:]
 ts=int(st.timestamp())+(np.arange(len(v))+2)*86400
 y=(a[1:,-1,1]>a[:-1,-1,1])[valid] if labels else None
 return ts[valid],v[valid],y

sets=[load(p,y) for p,y in zip(paths[:4],range(2013,2017))]
u,Z,_=load(paths[4],2021,False)
with np.load(paths[5],allow_pickle=False) as g: tt=g['t']
idx=np.searchsorted(u,tt);take=(idx<len(u))&(u[np.minimum(idx,len(u)-1)]==tt)
Z=Z[idx[take]];assert len(Z)==363
out={}
for j,k in enumerate(['rank_signed','rotation','absolute','time']):
 p=[]; gaps=[]; slopes=[]
 for S in (sets[-1:],sets):
  X=np.concatenate([q[1] for q in S])[:,j:j+1]; Y=np.concatenate([q[2] for q in S])
  m=LogisticRegression(C=1.,class_weight='balanced',solver='lbfgs').fit(X,Y)
  P=Z[:,j:j+1]; train=m.decision_function(X)>0; pred=m.decision_function(P)>0
  s=np.sign(m.coef_[0,0]);u=s*X.ravel();v=s*P.ravel()
  slopes.append(int(s));p.append(pred)
  assert len(set(train))==2, (k,len(S),'no finite gap')
  a=u[~train].max();b=u[train].min()
  assert s!=0 and a<b
  gap=(v>a)&(v<b)
  B=out.setdefault(k,{})
  B[str(len(S))]=dict(train=len(Y),score_gap=float(b-a),monitor_in_gap=int(gap.sum()))
  for name,cut in [('midpoint',(a+b)/2),('left_edge',a)]:
   assert np.array_equal(u>cut,train)
   changed=(v>cut)!=pred
   assert not (changed&~gap).any()
   B[str(len(S))][name+'_changes']=int(changed.sum())
  gaps.append(gap)
 flip=p[0]!=p[1]
 out[k]['cross_train_flips']=int(flip.sum());out[k]['cross_train_outside_both']=int((flip&~(gaps[0]|gaps[1])).sum())
 out[k]['slope_signs']=slopes
print(json.dumps(out,indent=2))
