"""Replay the preregistered J+1 feedback gate on fully revealed votes."""
import hashlib, json, os, sys
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression

PINS={
'intraday_path_efficiency':'eb2a469676b2fffe801ba751558af6beebda6ddf2bd79947ba0862f03b20b0a4',
'ordered_excursion':'ef3938b48f8c95fbd5130f850378895bd7606bbd1064249b72f712615630dd55',
'volume_translation':'16d953caa453193b8f7c408f499dfd2c06e417f37b423c3e41ff20dd3fa9c4e9',
'record_word':'1f1b6e4d8c12903840e86548a9e8dd8bf0a14a1f9fc15d5a30d8b7aa8053cfb8'}
files,root=map(Path,sys.argv[1:3])
saved=list(sys.argv)
D=86400
a0,a1,a2,a3=1514764800,1546300800,1577836800,1609459200
assert all(a%D==0 for a in (a0,a1,a2,a3))
keys=[]
for name,pin in PINS.items():
 f=files/(name+'.py'); code=f.read_bytes()
 assert hashlib.sha256(code).hexdigest()==pin
 source=code.decode()
 stop=source.index("\no=(z['t']//")
 prefix=source[:stop]
 allowed='for year in (2018,2019,2020,2021):'
 for old in ['for year in (2018,2019,2020,2021):','for year in (2019,2020,2021):']:
  prefix=prefix.replace(old,allowed)
 assert prefix.count(allowed)==1
 sys.argv=[str(f),str(root)]; ns={'__name__':'__main__'}
 exec(compile(prefix,str(f),'exec'),ns); sys.argv=saved
 keys.append(ns['tokens'] if 'tokens' in ns else ns['A'])
path=root/'daily39/private_predictions.npz'
assert hashlib.sha256(path.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
z=np.load(path); tt=z['t']; assert (tt<1640995200).all()
origin=(tt//D-1)*D
extra={}
for year in (2019,2020,2021):
 f=root/f'input/BTCUSD_bitstamp_1min_{year}.csv.gz'
 u=pd.read_csv(f,usecols=['datetime_utc','open','close'])
 ts=pd.to_datetime(u.datetime_utc,utc=True).astype('int64').to_numpy()//10**9
 assert (ts<1640995200).all() and (np.diff(ts)>0).all()
 pp=u.open.to_numpy(); cp=u.close.to_numpy()
 for j in np.flatnonzero(ts%D==0):
  if j+1439>=len(ts) or ts[j+1439]-ts[j]!=D-60:continue
  w=np.r_[pp[j],cp[j+59:j+1440:60]]
  if w.size!=25 or not np.isfinite(w).all() or np.any(w<=0):continue
  w=np.log(w);extra[ts[j]+D]=(abs(w[-1]-w[0]),np.ptp(w),np.sum(np.diff(w)**2))
common=np.array([all(o in k and o-D in k for k in keys) for o in origin])
m=(origin>=a0)&(origin<1640995200)&common
o,t,y,p,gap=origin[m],tt[m],z['y'][m].astype(bool),(z['additive'][m]>z['prior'][m]),np.abs(z['additive'][m]-z['prior'][m])
assert np.all(np.diff(o)>0)
def predict_year(start,end):
 tr=(o>=a0)&(o<start)&(t<start)
 te=(o>=start)&(o<end)&(t<end)&np.array([v in extra for v in o])
 # The original 2021 replay did not admit its previous-year boundary candle.
 if start==a3: te &= (o!=a3)
 ii=np.flatnonzero(te)
 assert tr.any() and y[tr].any() and (~y[tr]).any()
 weights=np.where(y[tr],1/y[tr].sum(),1/(~y[tr]).sum())
 disagreement=np.zeros(len(ii),int)
 for key in keys:
  stats={}
  for i,w in zip(np.flatnonzero(tr),weights):
   k=(key[o[i]],bool(p[i]));n,no,yes=stats.get(k,(0,0.,0.))
   stats[k]=(n+1,no+w*(not y[i]),yes+w*y[i])
  for j,i in enumerate(ii):
   n,no,yes=stats.get((key[o[i]],bool(p[i])),(0,0.,0.))
   disagreement[j]+= n>=32 and ((p[i] and no>yes) or (not p[i] and yes>no))
 return ii,disagreement,int(tr.sum())

train, vt, nfit0 = predict_year(a2,a3)
test, vv, nfit1 = predict_year(a3,1640995200)
assert len(train)==365 and len(test)==363
yt, pt, ot = y[test], p[test], o[test]
assert np.all(t[test]>=ot)
from collections import defaultdict, deque

def gate(grouped, online):
 table=defaultdict(lambda:[0,0])
 pending=deque()
 def key(i,v):return (bool(p[i]),int(v>=3)) if grouped else ()
 for i,v in zip(train,vt):
  if v>=2:
   assert t[i]<ot[0]
   pending.append((t[i],key(i,v),i))
 out=[]
 for i,v in zip(test,vv):
  while pending and pending[0][0]<o[i]:
   label,k,watched=pending.popleft()
   repair=bool(p[watched]!=y[watched])
   table[k][0]+=1
   table[k][1]+=repair
  k=key(i,v)
  n,m=table[k]
  out.append(v>=2 and n>=12 and 2*(m+1)>n+2)
  if online and v>=2:
   assert not pending or pending[-1][0]<t[i]
   pending.append((t[i],k,i))
 return np.array(out,dtype=bool)

def ba(q,a):return float((q[a].mean()+(~q[~a]).mean())/2)
half=ot<1625097600
groups=[[np.flatnonzero(h&(ot//604800==j)) for j in np.unique((ot//604800)[h])] for h in (half,~half)]
rng=np.random.default_rng(20261217)
draws=[]
for _ in range(1000):
 ii=np.concatenate([g[j] for g in groups for j in rng.integers(0,len(g),len(g))])
 if yt[ii].any() and (~yt[ii]).any():draws.append(ii)
def result(f):
 q=pt^f
 return dict(ba=ba(q,yt),delta=ba(q,yt)-ba(pt,yt),flips=int(f.sum()),
             repairs=int((f&(pt!=yt)).sum()),harms=int((f&(pt==yt)).sum()),
             halves=[ba(q[h],yt[h])-ba(pt[h],yt[h]) for h in (half,~half)],
             ci=np.quantile([ba(q[i],yt[i])-ba(pt[i],yt[i]) for i in draws],[.025,.975]).tolist())

def recency(half_life):
 history=[(int(t[i]),i) for i,v in zip(train,vt) if v>=2]
 out=[]
 for i,v in zip(test,vv):
  eligible=[(ts,win) for ts,win in history if ts<o[i]]
  weights=np.exp2(-np.array([o[i]-ts for ts,_ in eligible],float)/(D*half_life))
  weighted_repairs=float(np.dot(weights,[int(p[j]!=y[j]) for _,j in eligible]))
  out.append(v>=2 and weights.sum()>=12 and 2*weighted_repairs>weights.sum())
  if v>=2:history.append((int(t[i]),i))
 return np.array(out,dtype=bool)
arms={"fixed90":result(recency(90)),"fixed180":result(recency(180)),"online_shared":result(gate(False,True)),"two_votes":result(vv>=2)}
print(json.dumps(dict(n=(len(train),len(test)),baseline=ba(pt,yt),arms=arms),indent=2))
