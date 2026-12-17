"""Frozen causal router fit on genuinely forward-generated 2019 expert calls."""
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
 allowed='for year in (2018,2019,2020):'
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
for year in (2019,2020):
 f=root/f'input/BTCUSD_bitstamp_1min_{year}.csv.gz'
 u=pd.read_csv(f,usecols=['datetime_utc','open','close'])
 ts=pd.to_datetime(u.datetime_utc,utc=True).astype('int64').to_numpy()//10**9
 assert (ts<a3).all() and (np.diff(ts)>0).all()
 pp=u.open.to_numpy(); cp=u.close.to_numpy()
 for j in np.flatnonzero(ts%D==0):
  if j+1439>=len(ts) or ts[j+1439]-ts[j]!=D-60:continue
  w=np.r_[pp[j],cp[j+59:j+1440:60]]
  if w.size!=25 or not np.isfinite(w).all() or np.any(w<=0):continue
  w=np.log(w);extra[ts[j]+D]=(abs(w[-1]-w[0]),np.ptp(w),np.sum(np.diff(w)**2))
common=np.array([all(o in k and o-D in k for k in keys) for o in origin])
m=(origin>=a0)&(origin<a3)&common
o,t,y,p,gap=origin[m],tt[m],z['y'][m].astype(bool),(z['additive'][m]>z['prior'][m]),np.abs(z['additive'][m]-z['prior'][m])
assert np.all(np.diff(o)>0)
def predict_year(start,end):
 tr=(o>=a0)&(o<start)&(t<start)
 te=(o>=start)&(o<end)&(t<end)&np.array([v in extra for v in o])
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
tr,u,ntr=predict_year(a1,a2); te,v,nte=predict_year(a2,a3)
fit=u>0
result={'n2019':len(tr),'n2020':len(te),'fit_eligible':int(fit.sum()),'test_eligible':int((v>0).sum()),'expert_train':[ntr,nte]}
if min(len(tr),len(te))<280 or fit.sum()<30 or np.unique(y[tr][fit]).size<2 or np.unique((p[tr]!=y[tr])[fit]).size<2:
 print(json.dumps(result|{'status':'coverage_below_protocol'}));sys.exit(0)
def x(ii,k):return np.array([(j,gap[i],*extra[o[i]]) for i,j in zip(ii,k)],float)
X=x(tr,u)[fit]; W=x(te,v);mu=X.mean(axis=0);sd=X.std(axis=0);sd[sd==0]=1
yt=y[te];pt=p[te];ot=o[te]
yfit=y[tr][fit]
weight=np.where(yfit,1/yfit.sum(),1/(~yfit).sum());weight/=weight.mean()
model=LogisticRegression(C=.1,penalty='l2',solver='liblinear',random_state=20261217)
model.fit((X-mu)/sd,(p[tr]!=y[tr])[fit],sample_weight=weight)
f=(v>0)&(model.predict_proba((W-mu)/sd)[:,1]>.5)
def ba(q,a):return float((q[a].mean()+(~q[~a]).mean())/2)
half=ot<1593561600
rng=np.random.default_rng(20261217)
groups=[[np.flatnonzero(h&(ot//604800==j)) for j in np.unique((ot//604800)[h])] for h in (half,~half)]
draws=[]
for _ in range(1000):
 ii=np.concatenate([g[j] for g in groups for j in rng.integers(0,len(g),len(g))])
 if yt[ii].any() and (~yt[ii]).any():draws.append(ii)
def summ(f):
 w=pt^f
 return dict(ba=ba(w,yt),delta=ba(w,yt)-ba(pt,yt),flips=int(f.sum()),repairs=int((f&(pt!=yt)).sum()),harms=int((f&(pt==yt)).sum()),halves=[ba(w[h],yt[h])-ba(pt[h],yt[h]) for h in (half,~half)],ci=np.quantile([ba(w[i],yt[i])-ba(pt[i],yt[i]) for i in draws],[.025,.975]).tolist())
rng=np.random.default_rng(20261217)
strata=[(np.flatnonzero(h&(pt==s)&(v>0)),int((h&(pt==s)&f).sum())) for h in (half,~half) for s in (False,True)]
blind=[]
for _ in range(500):
 ff=np.zeros(len(te),bool)
 for ix,k in strata: ff[rng.choice(ix,k,replace=False)]=True
 blind.append(ba(pt^ff,yt))
result.update(ref=ba(pt,yt),router=summ(f),two_votes=summ(v>=2),blind=np.quantile(blind,[.025,.5,.975]).tolist(),blind_not_worse=float(np.mean(np.array(blind)>=ba(pt^f,yt))),blind_mean=float(np.mean(blind)),blocks=list(map(len,groups)),reps=len(draws))
print(json.dumps(result))
